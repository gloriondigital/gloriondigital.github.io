// Site settings.
// FORM_ENDPOINT: Google Apps Script web app URL (see google-sheets-form.gs).
// While empty, the form opens WhatsApp with the filled-in details instead.
const FORM_ENDPOINT = "https://script.google.com/macros/s/AKfycbzhm7PZWrwPoj6eRLsaReF38nsnD5x689AChu7I4f7Aj3G9_mJ-QRBSYKtsG8w0EQTi/exec";
// PANEL_ENDPOINT: Glorion Panel web formu adresi (panel › Müşteriler › Düzenle › Web formu adresi).
// Doluysa başvurular SADECE panele gider (Sheet'e gönderim durur). Boşsa eskisi gibi Sheet'e gider.
const PANEL_ENDPOINT = "https://wxrgcidiwpkvmkhnexxs.supabase.co/functions/v1/form-al?m=0eb32a59-5e19-433d-8dc5-a91253be759c&k=152978d21cc38a4ab09e6cd5d0acf82f04234bf483a1627d";
const WHATSAPP_NUMBER = "905434945528";

// Canlı eğitim pop-up'ı için kontenjan bilgisi.
// Boş bırakılırsa pop-up genel "kontenjan sınırlı" mesajını gösterir; sayı yazılırsa "son X kişilik yer" der.
// Lütfen yalnızca gerçek ve güncel sayıyı yazın (yanıltıcı aciliyet reklam mevzuatına aykırıdır).
const EGITIM_KALAN_KONTENJAN = null;   // örnek: 3
const EGITIM_DONEM_BASLANGIC = "";     // örnek: "17 Kasım"
