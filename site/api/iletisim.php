<?php
// Yavuz Metal iletisim formu -> info@hurdakablom.com
// Dosyalar sunucuda saklanmaz, sadece e-postaya eklenir.
declare(strict_types=1);
const ALICI   = 'info@hurdakablom.com';
const GONDEREN = 'info@hurdakablom.com';
const MAX_FOTO = 3;
const MAX_BOYUT = 5 * 1024 * 1024;

header('X-Content-Type-Options: nosniff');
$json = str_contains($_SERVER['HTTP_ACCEPT'] ?? '', 'application/json');

function bitir(bool $ok, string $mesaj = ''): void {
    global $json;
    if ($json) {
        header('Content-Type: application/json; charset=utf-8');
        http_response_code($ok ? 200 : 400);
        echo json_encode($ok ? ['ok' => true] : ['ok' => false, 'hata' => $mesaj], JSON_UNESCAPED_UNICODE);
    } else {
        header('Location: /iletisim.html?durum=' . ($ok ? 'ok' : 'hata') . '#form', true, 303);
    }
    exit;
}
function temiz(string $k, int $max): string {
    $v = trim((string)($_POST[$k] ?? ''));
    $v = preg_replace('/[\x00-\x08\x0B\x0C\x0E-\x1F\x7F]/u', '', $v) ?? '';
    return mb_substr($v, 0, $max);
}
function hataKaydi(string $m): void { @file_put_contents(__DIR__ . '/../data/form-hata.log', date('Y-m-d H:i:s') . ' ' . $m . "\n", FILE_APPEND | LOCK_EX); }
// info@ hesabi uzerinden SMTP ile gonderim (smtp-ayar.php varsa)
function smtpGonder(array $c, string $alici, string $konu, string $govde, array $basliklar): bool {
    $guv = $c['guvenlik'] ?? 'tls';
    $port = (int)($c['port'] ?? ($guv === 'ssl' ? 465 : 587));
    $adres = ($guv === 'ssl' ? 'ssl://' : 'tcp://') . $c['sunucu'] . ':' . $port;
    $s = @stream_socket_client($adres, $no, $hata, 15);
    if (!$s) { hataKaydi("SMTP baglanti hatasi: $hata"); return false; }
    stream_set_timeout($s, 15);
    $oku = function () use ($s): string { $r = ''; while (($l = fgets($s, 1024)) !== false) { $r .= $l; if (strlen($l) < 4 || $l[3] === ' ') break; } return $r; };
    $yaz = function (string $k, int $bek) use ($s, $oku): bool { fwrite($s, $k . "\r\n"); $r = $oku(); if ((int)substr($r, 0, 3) !== $bek) { hataKaydi('SMTP beklenmeyen yanit: ' . trim($r)); return false; } return true; };
    $ok = (int)substr($oku(), 0, 3) === 220 && $yaz('EHLO hurdakablom.com', 250);
    if ($ok && $guv === 'tls') {
        $ok = $yaz('STARTTLS', 220) && (stream_socket_enable_crypto($s, true, STREAM_CRYPTO_METHOD_TLS_CLIENT) || (hataKaydi('SMTP TLS kurulamadi') && false)) && $yaz('EHLO hurdakablom.com', 250);
    }
    $ok = $ok && $yaz('AUTH LOGIN', 334) && $yaz(base64_encode($c['kullanici']), 334) && $yaz(base64_encode($c['sifre']), 235)
        && $yaz('MAIL FROM:<' . GONDEREN . '>', 250) && $yaz("RCPT TO:<$alici>", 250) && $yaz('DATA', 354);
    if ($ok) {
        $ust = array_merge(["To: <$alici>", "Subject: $konu", 'Date: ' . date('r'), 'Message-ID: <' . bin2hex(random_bytes(8)) . '@hurdakablom.com>'], $basliklar);
        $veri = implode("\r\n", $ust) . "\r\n\r\n" . str_replace("\n.", "\n..", $govde);
        $ok = $yaz($veri . "\r\n.", 250);
    }
    @fwrite($s, "QUIT\r\n");
    fclose($s);
    return $ok;
}
function tekSatir(string $v): string { return trim(str_replace(["\r", "\n"], ' ', $v)); }

if (($_SERVER['REQUEST_METHOD'] ?? '') !== 'POST') { http_response_code(405); exit; }

// Bot korumasi: gizli alan dolu ya da form 3 saniyeden kisa surede gonderildiyse
if (!empty($_POST['website'])) bitir(true);
$t = (int)($_POST['t'] ?? 0);
// t: ziyaretcinin sayfada gecirdigi sure (ms). Bilgisayar saatinden bagimsiz.
if ($t > 0 && $t < 3000) bitir(false, 'Lütfen formu tekrar gönderin.');

// Basit hiz siniri: ayni IP'den saatte en fazla 5 mesaj
$ip = $_SERVER['HTTP_CF_CONNECTING_IP'] ?? $_SERVER['REMOTE_ADDR'] ?? '0'; // Cloudflare arkasinda gercek ziyaretci IP'si
$kayit = __DIR__ . '/../data/form-limit.json';
$limit = is_file($kayit) ? (json_decode((string)file_get_contents($kayit), true) ?: []) : [];
$simdi = time();
foreach ($limit as $k => $v) { $limit[$k] = array_values(array_filter($v, fn($x) => $x > $simdi - 3600)); if (!$limit[$k]) unset($limit[$k]); }
$anahtar = hash('sha256', $ip);
if (count($limit[$anahtar] ?? []) >= 5) bitir(false, 'Çok fazla deneme yapıldı, lütfen daha sonra tekrar deneyin ya da bizi arayın.');

$ad = tekSatir(temiz('ad', 80));
$tel = tekSatir(temiz('telefon', 20));
$eposta = tekSatir(temiz('eposta', 120));
$konum = tekSatir(temiz('konum', 80));
$tur = tekSatir(temiz('tur', 40));
$miktar = tekSatir(temiz('miktar', 40));
$mesaj = temiz('mesaj', 2000);

if ($ad === '' || $tel === '' || $konum === '') bitir(false, 'Lütfen yıldızlı alanları doldurun.');
if (!preg_match('/^[0-9+()\s-]{7,20}$/', $tel)) bitir(false, 'Telefon numarasını kontrol edin.');
if ($eposta !== '' && !filter_var($eposta, FILTER_VALIDATE_EMAIL)) bitir(false, 'E-posta adresini kontrol edin.');
if (empty($_POST['kvkk'])) bitir(false, 'Devam etmek için KVKK metnini onaylayın.');

// Fotograflar
$ekler = [];
if (!empty($_FILES['foto']['name'][0])) {
    $n = count($_FILES['foto']['name']);
    if ($n > MAX_FOTO) bitir(false, 'En fazla 3 fotoğraf ekleyebilirsiniz.');
    $izinli = ['image/jpeg' => 'jpg', 'image/png' => 'png', 'image/webp' => 'webp'];
    $finfo = new finfo(FILEINFO_MIME_TYPE);
    for ($i = 0; $i < $n; $i++) {
        if ($_FILES['foto']['error'][$i] === UPLOAD_ERR_NO_FILE) continue;
        if ($_FILES['foto']['error'][$i] !== UPLOAD_ERR_OK) bitir(false, 'Fotoğraf yüklenemedi.');
        $tmp = $_FILES['foto']['tmp_name'][$i];
        if (!is_uploaded_file($tmp) || filesize($tmp) > MAX_BOYUT) bitir(false, 'Her fotoğraf en fazla 5 MB olabilir.');
        $tip = $finfo->file($tmp);
        if (!isset($izinli[$tip]) || @getimagesize($tmp) === false) bitir(false, 'Sadece JPG, PNG veya WEBP fotoğraf ekleyebilirsiniz.');
        $ekler[] = ['ad' => 'foto-' . ($i + 1) . '.' . $izinli[$tip], 'tip' => $tip, 'veri' => (string)file_get_contents($tmp)];
    }
}

$govde = "Web sitesi iletişim formundan yeni mesaj\n\n"
    . "Ad soyad : $ad\nTelefon  : $tel\nE-posta  : " . ($eposta ?: '-') . "\nİl/ilçe  : $konum\n"
    . "Hurda    : $tur\nMiktar   : " . ($miktar ?: '-') . "\nFotoğraf : " . count($ekler) . " adet\n\nMesaj:\n" . ($mesaj ?: '-') . "\n";

$sinir = 'ym_' . bin2hex(random_bytes(12));
$basliklar = [
    'From: Yavuz Metal Web <' . GONDEREN . '>',
    'MIME-Version: 1.0',
    'Content-Type: multipart/mixed; boundary="' . $sinir . '"',
];
if ($eposta !== '') $basliklar[] = 'Reply-To: ' . $eposta;

$icerik = "--$sinir\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: base64\r\n\r\n"
    . chunk_split(base64_encode($govde));
foreach ($ekler as $e) {
    $icerik .= "--$sinir\r\nContent-Type: {$e['tip']}; name=\"{$e['ad']}\"\r\nContent-Transfer-Encoding: base64\r\n"
        . "Content-Disposition: attachment; filename=\"{$e['ad']}\"\r\n\r\n" . chunk_split(base64_encode($e['veri']));
}
$icerik .= "--$sinir--";

$konu = '=?UTF-8?B?' . base64_encode("Web formu: $ad - $tur") . '?=';
$ayar = dirname(__DIR__, 2) . '/smtp-ayar.php'; // public_html disinda, sifre burada durur
if (is_file($ayar)) {
    $ok = smtpGonder(require $ayar, ALICI, $konu, $icerik, $basliklar);
} else {
    $ok = mail(ALICI, $konu, $icerik, implode("\r\n", $basliklar), '-f' . GONDEREN);
    if (!$ok) hataKaydi('Ayar dosyasi bulunamadi: ' . $ayar . ' / mail() basarisiz');
}

if ($ok) {
    $limit[$anahtar][] = $simdi;
    @file_put_contents($kayit, json_encode($limit), LOCK_EX);
    bitir(true);
}
bitir(false, 'Mesaj gönderilemedi, lütfen bizi telefonla arayın.');
