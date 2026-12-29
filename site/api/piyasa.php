<?php
// LME metal fiyatlari (westmetall.com, gunluk kapanis / cash settlement) + TCMB USD ve EUR kuru.
// 1 saat onbellek. Kaynaklara ulasilamazsa son bilinen degerler, o da yoksa assets/piyasa-yedek.json.
declare(strict_types=1);
header('Content-Type: application/json; charset=utf-8');
header('Cache-Control: public, max-age=900');
header('X-Content-Type-Options: nosniff');

$dir = __DIR__ . '/../data';
$cache = "$dir/piyasa-cache.json";
$gecmis = "$dir/piyasa-gecmis.json";
if (is_file($cache) && time() - filemtime($cache) < 3600) { readfile($cache); exit; }

$ctx = stream_context_create(['http' => ['timeout' => 8, 'user_agent' => 'Mozilla/5.0 (compatible; YavuzMetal/1.0)']]);
$out = is_file($cache) ? (json_decode((string)file_get_contents($cache), true) ?: []) : [];
if (!$out) $out = json_decode((string)@file_get_contents(__DIR__ . '/../assets/piyasa-yedek.json'), true) ?: [];

// 1) TCMB kurlari
$xml = @file_get_contents('https://www.tcmb.gov.tr/kurlar/today.xml', false, $ctx);
if ($xml) {
    libxml_use_internal_errors(true);
    $doc = simplexml_load_string($xml, 'SimpleXMLElement', LIBXML_NONET);
    if ($doc) {
        foreach ($doc->Currency as $c) {
            $kod = (string)$c['CurrencyCode'];
            if ($kod === 'USD' || $kod === 'EUR') {
                $v = (float)str_replace(',', '.', (string)$c->ForexSelling);
                if ($v > 0) $out['kur'][$kod] = round($v, 4);
            }
        }
        $out['kur']['tarih'] = (string)$doc['Tarih'];
    }
}

// 2) LME (westmetall tablo sayfasi)
$html = @file_get_contents('https://www.westmetall.com/en/markdaten.php?action=show_table', false, $ctx);
if ($html) {
    $txt = preg_replace('/\s+/u', ' ', html_entity_decode(strip_tags(str_replace('<', ' <', $html))));
    $adlar = ['bakir' => 'Copper', 'aluminyum' => 'Aluminium', 'cinko' => 'Zinc', 'kursun' => 'Lead', 'nikel' => 'Nickel', 'kalay' => 'Tin'];
    $tarih = preg_match('/(\d{1,2})\.\s*(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{4})/', $txt, $m)
        ? date('Y-m-d', strtotime("$m[1] $m[2] $m[3]")) : date('Y-m-d');
    $hist = is_file($gecmis) ? (json_decode((string)file_get_contents($gecmis), true) ?: []) : [];
    foreach ($adlar as $k => $en) {
        if (preg_match('/\b' . $en . '\b\s+([\d,]+\.\d{2})/', $txt, $mm)) {
            $v = (float)str_replace(',', '', $mm[1]);
            if ($v < 100 || $v > 200000) continue; // mantiksiz deger: atla
            $hist[$k][$tarih] = $v;
            ksort($hist[$k]);
            $hist[$k] = array_slice($hist[$k], -10, null, true);
            $gunler = array_keys($hist[$k]);
            $once = count($gunler) > 1 ? $hist[$k][$gunler[count($gunler) - 2]] : null;
            $out['lme'][$k] = ['usd' => $v, 'degisim' => $once ? round(($v - $once) / $once * 100, 2) : null];
        }
    }
    $out['lmeTarih'] = $tarih;
    @file_put_contents($gecmis, json_encode($hist), LOCK_EX);
}

$out['guncelleme'] = date('c');
$json = json_encode($out, JSON_UNESCAPED_UNICODE);
@file_put_contents($cache, $json, LOCK_EX);
echo $json;
