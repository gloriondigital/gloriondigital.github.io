# -*- coding: utf-8 -*-
"""Blog content for gloriondigital.github.io.

To add a post: append a dict to POSTS (newest first is not required — the list is
sorted by date), then run:  python3 tools/build_blog.py

Inline link placeholders (resolved per language):
  [[services|anchor text]]   → homepage services section
  [[training|anchor text]]   → live training section
  [[contact|anchor text]]    → contact / form section
  [[post:<key>|anchor text]] → another post (by key)
"""

POSTS = [
{
  "key": "benzer-kitle",
  "date": "2026-12-24",
  "minutes": 7,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["yeniden-hedefleme", "donusum-api", "anaokulu"],
  "tr": {
    "slug": "benzer-hedef-kitle-nedir",
    "title": "Benzer hedef kitle nedir? Meta'da lookalike kitle oluşturma",
    "desc": "Benzer hedef kitle (lookalike) nedir, Meta'da nasıl oluşturulur? Kaynak kitle seçimi, yüzde ayarı, en az 100 kişi kuralı ve Advantage+ kitleyle kullanımı.",
    "answer": "Benzer hedef kitle (lookalike audience), Meta'nın sizin seçtiğiniz bir kaynak kitleye, örneğin müşteri listenize ya da site ziyaretçilerinize, en çok benzeyen yeni kişileri bulduğu kitledir. Reklam Yöneticisi'nde Hedef Kitleler bölümünden, en az 100 kişilik bir kaynak kitle seçip benzerlik yüzdesini belirleyerek oluşturulur; %1 en benzer, daha yüksek yüzdeler daha geniş ama daha az benzer kitle demektir.",
    "body": """
<p>Reklam vermeye başlayan işletmelerin ilk takıldığı yer genellikle kitle seçimidir: “Kime göstereyim?” İlgi alanları tahmine dayanır; oysa elinizde zaten çok değerli bir bilgi vardır: sizden alışveriş yapan, size yazan, sitenizi gezen kişiler. Benzer hedef kitle, bu kişileri bir örnek olarak kullanıp Meta'dan “bunlara benzeyen yeni kişileri bul” demenin yoludur. Bu yazıda benzer hedef kitlenin ne olduğunu, Meta'da nasıl oluşturduğumuzu ve nerede işe yarayıp nerede yaramadığını anlatıyoruz.</p>
<h2>Benzer hedef kitle (lookalike) nedir?</h2>
<p>Meta'nın geliştirici dokümanı benzer hedef kitleyi, yerleşik müşterilerinize en çok benzeyen kişileri hedeflemenin yolu olarak tanımlar: Meta, seçtiğiniz kişileri “tohum” (kaynak) olarak alır ve onlara benzeyen kişilerden yeni bir kitle oluşturur (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Yani benzer kitle, sizi henüz tanımayan ama mevcut müşterilerinize benzeyen insanlara ulaşmak içindir.</p>
<p>Bu, yeniden hedeflemenin tersidir. Yeniden hedeflemede sizi zaten tanıyan kişilere tekrar ulaşırsınız; nasıl kurulduğunu [[post:yeniden-hedefleme|Meta'da yeniden hedefleme rehberimizde]] anlattık. Benzer kitlede ise bu tanıdık kişiler yalnızca örnek olarak kullanılır; reklamı görecek olanlar yeni kişilerdir.</p>
<h2>Benzer hedef kitle için hangi kaynak kitleyi seçmelisiniz?</h2>
<p>Kaynak kitle, benzer kitlenin kalitesini belirleyen en önemli seçimdir. Meta'ya göre en az 100 kişilik bir özel hedef kitleniz varsa ondan benzer kitle oluşturabilirsiniz ve bu 100 kişinin aynı ülkeden olması gerekir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Jon Loomer'ın rehberine göre Meta, kaynak kitle için 1.000 ile 5.000 kişi arasını önerir (<a href="https://www.jonloomer.com/meta-ads-lookalike-audiences/" target="_blank" rel="noopener">Jon Loomer</a>). Bizim deneyimimizde sayıdan çok kaynağın niteliği önemlidir:</p>
<table>
<thead><tr><th>Kaynak kitle</th><th>Ne zaman iyi çalışır?</th><th>Dikkat edilecek nokta</th></tr></thead>
<tbody>
<tr><td>Müşteri listesi (satın alanlar)</td><td>Gerçek müşterilerinize benzeyen kişileri istiyorsanız</td><td>Listeyi KVKK'ya uygun topladığınızdan emin olun</td></tr>
<tr><td>Site ziyaretçileri / satın alma yapanlar</td><td>E-ticarette, sitenizde piksel kuruluysa</td><td>Ölçüm eksikse kaynak da eksik olur</td></tr>
<tr><td>İnstagram / Facebook etkileşimi</td><td>Yeni hesaplarda, müşteri listesi küçükken</td><td>Etkileşim, satın alma niyeti kadar güçlü bir sinyal değildir</td></tr>
<tr><td>Form dolduranlar / mesaj atanlar</td><td>Hizmet işletmelerinde, başvuru odaklı kampanyalarda</td><td>Yalnızca nitelikli başvuruları kaynak yapmak daha iyi sonuç verir</td></tr>
</tbody>
</table>
<p>Site ziyaretçisi ve satın alma kaynakları için sitenizdeki ölçümün doğru çalışması gerekir. Tarayıcı kısıtlamaları yüzünden pikselin kaçırdığı satışları da yakalamak için [[post:donusum-api|Meta Dönüşüm API kurulumunu]] öneriyoruz.</p>
<h2>Meta'da benzer hedef kitle nasıl oluşturulur?</h2>
<ol>
<li><strong>Kaynak kitleyi hazırlayın.</strong> Reklam Yöneticisi'nde Hedef Kitleler bölümüne girin ve önce kaynak olacak özel hedef kitleyi (müşteri listesi, site ziyaretçileri, etkileşim) oluşturun.</li>
<li><strong>Benzer hedef kitle oluşturun.</strong> “Hedef kitle oluştur” menüsünden “Benzer hedef kitle”yi seçin ve kaynak olarak hazırladığınız kitleyi işaretleyin.</li>
<li><strong>Konumu seçin.</strong> Benzerlik, seçilen ülke ya da bölgedeki kişiler arasında hesaplanır. Meta'nın Ekim 2026'da güncellenen dokümanına göre Marketing API v27.0 ve sonrasında benzer kitle oluşturulurken ülke bilgisi artık alınmıyor; benzer kitle, reklam setinde seçtiğiniz konumlara gösteriliyor ve reklam setinde konum hedeflemesi olması zorunlu (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Bu yüzden konumu reklam setinde mutlaka net belirleyin.</li>
<li><strong>Yüzdeyi belirleyin.</strong> %1, seçilen konumda kaynak kitlenize en çok benzeyen kişileri; daha yüksek yüzdeler daha geniş ama daha az benzer bir kitleyi ifade eder. Meta'nın dokümanında “Benzerlik” ön ayarı %1, “Daha geniş erişim” ön ayarı %5 olarak geçer (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Jon Loomer'a göre aynı kaynaktan tek seferde birden fazla yüzde seçip ayrı kitleler oluşturabilirsiniz (<a href="https://www.jonloomer.com/meta-ads-lookalike-audiences/" target="_blank" rel="noopener">Jon Loomer</a>).</li>
<li><strong>Kitlenin dolmasını bekleyin.</strong> Meta'ya göre benzer kitlenin tamamen dolması 1–6 saat sürebilir; kitle bir reklam setinde kullanıldığı sürece üyeleri 3 günde bir yenilenir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Reklam setine ekleyin.</strong> Reklam seti düzeyinde kitle bölümüne benzer kitleyi ekleyin; mevcut müşterilerinizi ve son dönemde satın alanları hariç tutmayı unutmayın.</li>
</ol>
<h2>Advantage+ kitle açıkken benzer kitle hâlâ işe yarar mı?</h2>
<p>Meta, yeni kampanyalarda giderek daha geniş, otomatik hedeflemeye yöneliyor. Advantage+ kitle açıkken lokasyon, minimum yaş, dil ve hariç tutulan özel hedef kitleler kesin sınır olarak korunur; diğer seçimler ise Meta için birer öneri gibi çalışır (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). Bu durumda benzer kitleyi bir “kitle önerisi” olarak eklemek, Meta'ya kimi aradığınızı söyleyen güçlü bir sinyaldir. Benzer kitleyi kendi başına bir sınır olarak kullanmak isterseniz Advantage+ kitleyi kapatıp klasik kitle seçeneklerini kullanmanız gerekir. Hangisinin sizin hesabınızda daha iyi çalıştığını, aynı bütçe ve aynı reklamlarla iki ayrı reklam setinde karşılaştırarak görmek en sağlıklı yoldur.</p>
<p>Okul, klinik ya da mağaza gibi belirli bir bölgeye hizmet veren işletmelerde benzer kitleyi mutlaka dar bir lokasyonla birlikte kullanın. Anaokulları için bunu nasıl kurduğumuzu [[post:anaokulu|anaokulu reklamında doğru veliye ulaşmak]] yazımızda adım adım anlattık.</p>
<h2>Benzer hedef kitle hangi durumlarda kullanılamaz?</h2>
<ul>
<li><strong>Özel reklam kategorileri:</strong> Konut gibi özel reklam kategorilerinde benzer kitle seçenekleri kısıtlanır; emlak reklamlarında bu kuralları [[post:emlak|emlak reklamı rehberimizde]] özetledik.</li>
<li><strong>Hassas bilgi çağrıştıran kitleler:</strong> Meta, 2 Eylül 2025'ten itibaren belirli bir sağlık durumunu ya da finansal durumu çağrıştıran özel hedef kitleleri işaretlemeye ve yeni kampanyalarda kullanılmasını engellemeye başladığını duyurdu; işaretlenmiş bir kaynaktan benzer kitle de oluşturulamıyor (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Uzun süre kullanılmayan kitleler:</strong> Aynı dokümana göre iki yıldan uzun süredir aktif bir reklamda kullanılmayan benzer kitlelerin süresi dolmuş sayılıyor ve ardından siliniyor. Eski kitlelerinizi düzenli kontrol edin.</li>
</ul>
<h2>Benzer kitlede en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Sayfayı beğenen herkesi ya da yarışma katılımcılarını kaynak yapmak. Kaynak ne kadar alakasızsa benzer kitle de o kadar alakasız olur.</li>
<li>Mevcut müşterileri hariç tutmamak; bütçenin bir kısmı zaten sizi tanıyan kişilere gider.</li>
<li>Bir kaynaktan benzer kitle oluşturup aylarca aynı kaynakla devam etmek. Müşteri listenizi düzenli güncelleyin.</li>
<li>İlk birkaç günün sonucuna bakıp kitleyi kapatmak; reklam setinin öğrenmesi için yeterli sonuç gerekir.</li>
</ul>
<h2>Benzer kitlelerinizi birlikte kuralım mı?</h2>
<p>Benzer hedef kitle tek başına sonuç garanti etmez; doğru kaynak, doğru ölçüm ve iyi bir reklam ile birlikte çalışır. Kitle yapınızı sizin için kurmamızı isterseniz [[services|Meta reklam yönetimi hizmetimize]] göz atabilir, bu ayarları kendi hesabınızda uygulayarak öğrenmek isterseniz [[training|canlı Meta reklam eğitimimize]] katılabilirsiniz.</p>
""",
    "faq": [
      ("Benzer hedef kitle nedir?", "Benzer hedef kitle (lookalike), Meta'nın sizin seçtiğiniz bir kaynak kitleye, örneğin müşteri listenize, en çok benzeyen yeni kişileri bulduğu kitledir. Amaç, sizi henüz tanımayan ama müşterilerinize benzeyen insanlara ulaşmaktır."),
      ("Benzer hedef kitle için en az kaç kişi gerekir?", "Meta'ya göre kaynak kitlede aynı ülkeden en az 100 kişi olmalıdır. Daha iyi sonuç için Meta'nın 1.000 ile 5.000 kişilik kaynakları önerdiği belirtilir; kaynağın niteliği sayıdan da önemlidir."),
      ("Benzer kitlede %1 mi seçilmeli, %5 mi?", "%1 kaynak kitlenize en çok benzeyen, daha küçük bir kitledir; %5 ve üzeri daha geniş ama daha az benzer bir kitledir. Küçük bütçelerde %1 ile başlayıp sonuç maliyeti oturdukça geniş yüzdeleri test etmek pratik bir yoldur."),
      ("Benzer kitle ile yeniden hedefleme arasındaki fark nedir?", "Yeniden hedefleme sizi zaten tanıyan kişilere tekrar reklam gösterir. Benzer kitle ise bu kişileri yalnızca örnek olarak kullanır ve onlara benzeyen yeni kişilere ulaşır."),
      ("Benzer hedef kitle ne kadar sürede hazır olur?", "Meta'nın dokümanına göre benzer kitlenin tamamen dolması 1–6 saat sürebilir. Kitle bir reklam setinde kullanıldığı sürece üyeleri 3 günde bir yenilenir."),
    ],
  },
  "en": {
    "slug": "meta-lookalike-audiences",
    "title": "What is a lookalike audience? How to create one on Meta",
    "desc": "What is a lookalike audience and how do you create one on Meta? Picking a source, the 100-person minimum, the percentage setting and Advantage+ audience.",
    "answer": "A lookalike audience is a group of new people Meta finds because they closely resemble a source audience you choose, such as your customer list or website visitors. You create it under Audiences in Ads Manager by picking a source of at least 100 people and a similarity percentage: 1% is the closest match, and higher percentages are broader but less similar.",
    "body": """
<p>When businesses start advertising, the first question that trips them up is usually who to show the ads to. Interest targeting is a guess, but you already hold something far more useful: the people who buy from you, message you or browse your site. A lookalike audience uses those people as a template and asks Meta to find more people like them. Below we explain what lookalikes are, how we set them up on Meta, and where they help and where they don't.</p>
<h2>What is a lookalike audience?</h2>
<p>Meta's developer documentation describes lookalikes as a way to target the people most like your established customers: Meta takes a set of people as a “seed” and builds an audience of similar people (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). In other words, a lookalike is for reaching people who don't know you yet but look like the customers you already have.</p>
<p>That's the opposite of retargeting, where you go back to people who already know you; we cover the setup in our [[post:yeniden-hedefleme|guide to retargeting on Meta]]. With a lookalike, those familiar people are only the example. The people who see the ad are new.</p>
<h2>Which source audience should you use for a lookalike?</h2>
<p>The source is the single biggest factor in how good a lookalike is. Meta says you can build a lookalike from a Custom Audience of at least 100 people, and those 100 need to be from the same country (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). According to Jon Loomer's guide, Meta recommends a source of 1,000 to 5,000 people (<a href="https://www.jonloomer.com/meta-ads-lookalike-audiences/" target="_blank" rel="noopener">Jon Loomer</a>). In our experience, the quality of the source matters more than its size:</p>
<table>
<thead><tr><th>Source audience</th><th>When it works well</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Customer list (buyers)</td><td>When you want people like your real customers</td><td>Make sure the list was collected in line with privacy law</td></tr>
<tr><td>Website visitors / purchasers</td><td>E-commerce sites with the pixel installed</td><td>If tracking is incomplete, so is the source</td></tr>
<tr><td>Instagram / Facebook engagers</td><td>New accounts with a small customer list</td><td>Engagement is a weaker signal than purchase intent</td></tr>
<tr><td>Lead form submitters / people who messaged</td><td>Service businesses running lead campaigns</td><td>Using only qualified leads as the source works better</td></tr>
</tbody>
</table>
<p>Visitor and purchaser sources only work if your site tracking is accurate. To catch the sales the browser pixel misses, we recommend [[post:donusum-api|setting up the Meta Conversions API]].</p>
<h2>How do you create a lookalike audience on Meta?</h2>
<ol>
<li><strong>Build the source first.</strong> Go to Audiences in Ads Manager and create the Custom Audience you'll use as the source: a customer list, website visitors or engagers.</li>
<li><strong>Create the lookalike.</strong> Under “Create audience”, choose “Lookalike audience” and select your source.</li>
<li><strong>Set the location.</strong> Similarity is worked out among people in the chosen country or region. Meta's documentation, updated in October 2026, says that from Marketing API v27.0 the country fields are no longer accepted when creating a lookalike; the lookalike delivers to the locations in your ad set, and the ad set must include location targeting (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). So always set the location clearly in the ad set.</li>
<li><strong>Pick a percentage.</strong> 1% is the people in that location most similar to your source; higher percentages give a bigger but looser audience. Meta's documentation lists a “Similarity” preset at 1% and a “Greater reach” preset at 5% (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Jon Loomer notes you can create several percentages from the same source in one go (<a href="https://www.jonloomer.com/meta-ads-lookalike-audiences/" target="_blank" rel="noopener">Jon Loomer</a>).</li>
<li><strong>Give it time to fill.</strong> Meta says a lookalike can take 1–6 hours to fully populate, and it refreshes its members every 3 days as long as it's used in an ad set (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Add it to the ad set.</strong> Add the lookalike in the ad set's audience section, and exclude existing customers and recent buyers.</li>
</ol>
<h2>Do lookalikes still matter with Advantage+ audience on?</h2>
<p>Meta keeps pushing new campaigns towards broad, automated targeting. With Advantage+ audience on, location, minimum age, language and excluded Custom Audiences stay as hard limits, while your other choices act as suggestions (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). Adding a lookalike as an audience suggestion is then a strong signal that tells Meta who you're looking for. If you want the lookalike to work as a hard boundary, you need to switch Advantage+ audience off and use the original audience options. The cleanest way to see which works better for your account is two ad sets with the same budget and the same ads.</p>
<p>For businesses serving a local area, like a school, clinic or shop, always pair a lookalike with a tight location. We walk through how we do this for preschools in [[post:anaokulu|targeting the right parents with preschool ads]].</p>
<h2>When can't you use a lookalike audience?</h2>
<ul>
<li><strong>Special ad categories:</strong> In categories such as Housing, lookalike options are restricted; we summarise the rules for property ads in our [[post:emlak|real estate Facebook ads guide]].</li>
<li><strong>Audiences that suggest sensitive information:</strong> Meta announced that from September 2, 2025 it began flagging Custom Audiences that suggest specific health conditions or financial status and blocking them from new campaigns; a lookalike can't be created from a flagged source either (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Long-unused audiences:</strong> The same documentation says lookalikes not used in an active ad for over two years are marked as expiring and then deleted. Review old audiences regularly.</li>
</ul>
<h2>What are the most common lookalike mistakes?</h2>
<ul>
<li>Using everyone who liked the Page or entered a giveaway as the source. An unrelated source gives you an unrelated lookalike.</li>
<li>Not excluding existing customers, so part of the budget goes to people who already know you.</li>
<li>Building a lookalike once and running it for months on a stale source. Refresh your customer list regularly.</li>
<li>Switching the audience off after a few days; the ad set needs enough results to learn.</li>
</ul>
<h2>Want help setting up your lookalikes?</h2>
<p>A lookalike audience won't guarantee results on its own; it works alongside the right source, accurate tracking and a good ad. If you'd like us to build your audience structure, take a look at our [[services|Meta ads management service]], or learn to apply these settings on your own account in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("What is a lookalike audience?", "A lookalike audience is a group of new people Meta finds because they closely resemble a source audience you choose, such as your customer list. The goal is to reach people who don't know you yet but look like your customers."),
      ("How many people do you need for a lookalike audience?", "Meta requires at least 100 people from the same country in the source audience. Meta is reported to recommend 1,000 to 5,000 people for better results, but the quality of the source matters even more than its size."),
      ("Should you choose a 1% or 5% lookalike?", "A 1% lookalike is the smallest group and the closest match to your source; 5% and above are broader but less similar. On small budgets, starting with 1% and testing wider percentages once your cost per result settles is a practical approach."),
      ("What's the difference between a lookalike and retargeting?", "Retargeting shows ads again to people who already know you. A lookalike only uses those people as an example and reaches new people who resemble them."),
      ("How long does a lookalike audience take to be ready?", "According to Meta's documentation, a lookalike can take 1–6 hours to fully populate. As long as it's used in an ad set, its members refresh every 3 days."),
    ],
  },
},

{
  "key": "roas",
  "date": "2026-12-22",
  "minutes": 7,
  "cat": ("E-Ticaret", "E-Commerce"),
  "related": ["donusum-api", "katalog", "reklam-butcesi"],
  "tr": {
    "slug": "roas-nedir-nasil-hesaplanir",
    "title": "ROAS nedir, nasıl hesaplanır? Meta reklamları için rehber",
    "desc": "ROAS nedir, nasıl hesaplanır? Reklam harcamasının getirisini doğru okumak, başa baş ROAS'ı kâr marjınızdan bulmak ve Meta'da ROAS'ı etkileyen ayarlar.",
    "answer": "ROAS (reklam harcamasının getirisi), reklamlardan gelen satış tutarının reklam harcamasına bölünmesiyle bulunur: 10.000 TL harcayıp 40.000 TL satış getirdiyseniz ROAS 4'tür. Ancak yüksek ROAS kâr anlamına gelmez; zarar etmemek için gereken en düşük ROAS'ı kendi brüt kâr marjınızdan hesaplamanız ve Meta'nın satışları doğru ölçtüğünden emin olmanız gerekir.",
    "body": """
<p>E-ticaret yapan işletme sahipleriyle konuştuğumuzda en sık duyduğumuz cümlelerden biri şu: “Reklam Yöneticisi ROAS 3 diyor ama kasaya para girmiyor.” ROAS, reklamın satışa etkisini tek bir sayıyla gösterdiği için çok kullanılır; ama yanlış okunduğunda yanlış kararlara da en çok onun yüzünden gidilir. Bu yazıda ROAS'ın ne olduğunu, nasıl hesaplandığını, sizin işletmeniz için hangi seviyenin başa baş olduğunu ve Meta'da bu sayıyı neyin etkilediğini anlatıyoruz.</p>
<h2>ROAS nedir?</h2>
<p>ROAS, İngilizce “return on ad spend” ifadesinin kısaltmasıdır ve reklama harcadığınız her 1 TL'nin karşılığında ne kadar satış (dönüşüm değeri) elde ettiğinizi gösterir. Google Ads da hedef ROAS'ı, reklama harcadığınız her birim para için elde etmek istediğiniz ortalama dönüşüm değeri (örneğin gelir) olarak tanımlar (<a href="https://support.google.com/google-ads/answer/6268637?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Meta'nın Reklam Yöneticisi'nde de satın alma ROAS'ı adıyla raporlanan bir metrik bulunur (<a href="https://www.facebook.com/business/help/274294333328345" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</p>
<h2>ROAS nasıl hesaplanır?</h2>
<p>Formül basittir: <strong>ROAS = reklamlardan gelen satış tutarı ÷ reklam harcaması</strong>. Sonuç oran olarak (ör. 4) ya da yüzde olarak (ör. %400) yazılabilir. Google'ın örneği de bu şekildedir: 1 dolarlık reklam harcamasından 5 dolar satış hedefleyen bir mağaza için hedef ROAS %500'dür (<a href="https://support.google.com/google-ads/answer/6268637?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>).</p>
<table>
<thead><tr><th>Reklam harcaması</th><th>Reklamdan gelen satış</th><th>ROAS</th></tr></thead>
<tbody>
<tr><td>10.000 TL</td><td>20.000 TL</td><td>2 (%200)</td></tr>
<tr><td>10.000 TL</td><td>40.000 TL</td><td>4 (%400)</td></tr>
<tr><td>10.000 TL</td><td>8.000 TL</td><td>0,8 (%80)</td></tr>
</tbody>
</table>
<p>Tablodaki rakamlar yalnızca hesap yöntemini göstermek içindir. Dikkat edilmesi gereken nokta, “satış tutarı”nın ciro olmasıdır; ürün maliyeti, kargo, iade ve ödeme komisyonları bu sayının içinden henüz düşülmemiştir.</p>
<h2>Başa baş ROAS nasıl bulunur?</h2>
<p>“İyi ROAS kaç olmalı?” sorusunun herkese uyan bir cevabı yoktur, çünkü cevap kâr marjınıza bağlıdır. Biz önce zarar etmemek için gereken en düşük ROAS'ı, yani başa baş ROAS'ı hesaplıyoruz:</p>
<ol>
<li><strong>Ortalama sipariş tutarını bulun.</strong> Son birkaç ayın siparişlerinden KDV hariç ortalama sepet tutarını çıkarın.</li>
<li><strong>Brüt kâr marjını hesaplayın.</strong> Ürün maliyeti, kargo, paketleme, ödeme komisyonu ve ortalama iade kaybını düştükten sonra satış tutarının yüzde kaçı size kalıyor?</li>
<li><strong>Başa baş ROAS'ı hesaplayın.</strong> Başa baş ROAS = 1 ÷ brüt kâr marjı. Örnek: marjınız %25 ise başa baş ROAS 1 ÷ 0,25 = 4'tür. Bu durumda ROAS 3 olan bir kampanya, ciro getirse de her satışta zarar ettiriyordur.</li>
<li><strong>Hedef ROAS'ı belirleyin.</strong> Başa baş seviyesinin üzerine istediğiniz kâr payını ekleyin. Tekrar satın alan müşteriniz çoksa, ilk siparişte başa baş seviyesine yakın bir ROAS'ı bilerek kabul edebilirsiniz.</li>
<li><strong>Ölçümü kontrol edin.</strong> Reklam Yöneticisi'ndeki satış sayısını kendi sipariş panelinizle karşılaştırın. Arada büyük fark varsa ROAS'a dayanarak bütçe kararı vermeyin.</li>
</ol>
<p>Aynı mantıkla bütçeyi de geriye doğru hesaplayabilirsiniz; adımlarını [[post:reklam-butcesi|Meta reklam bütçesi nasıl hesaplanır]] yazımızda anlattık.</p>
<h2>Meta'daki ROAS neden sipariş panelinizle tutmuyor?</h2>
<p>Meta'daki ROAS, Meta'nın reklama atfettiği satışlara dayanır; bu yüzden kendi panelinizdeki satış rakamıyla birebir aynı olmaz. En sık üç sebep görüyoruz:</p>
<ul>
<li><strong>Eksik ölçüm:</strong> Satın alma etkinliği yalnızca tarayıcıdaki pikselden gidiyorsa reklam engelleyiciler ve tarayıcı kısıtlamaları yüzünden bazı satışlar Meta'ya ulaşmaz. Sunucu tarafından da veri göndermek için [[post:donusum-api|Meta Dönüşüm API kurulumunu]] öneriyoruz.</li>
<li><strong>Değer gönderilmemesi:</strong> Purchase etkinliğinde sipariş tutarı ve para birimi gitmiyorsa Meta satış sayısını görür ama ROAS hesaplayamaz.</li>
<li><strong>İlişkilendirme ayarı:</strong> Meta, satışı belirli bir süre içinde reklama tıklayan ya da reklamı gören kişilere bağlar. Reklam Yöneticisi'nde gösterilen bildirime göre 5 Kasım 2026'dan itibaren web sitesi ve mağaza dönüşümleri, tıklama sonuçlarında yalnızca bağlantı tıklamalarından sonra raporlanıyor; beğeni, yorum gibi etkileşimlerden sonraki satışlar ayrı bir “etkileşim sonrası” (engage-through) ilişkilendirmesinde gösteriliyor (<a href="https://www.jonloomer.com/qvt/click-attribution-reporting-update/" target="_blank" rel="noopener">Jon Loomer</a>). Bu tarihten önceki ve sonraki ROAS'ı karşılaştırırken bu değişikliği hesaba katın.</li>
</ul>
<h2>Meta'da ROAS'ı hangi ayarlar etkiler?</h2>
<p>Meta'nın geliştirici dokümanına göre, reklam harcamasının getirisi ana başarı ölçünüzse ve işlem değerlerini Meta'ya gönderebiliyorsanız, değer optimizasyonu ile birlikte minimum ROAS (ROAS hedefi) teklif stratejisi kullanılabilir. Aynı doküman, bu eşiği çok yüksek belirlemenin reklamın yeterince gösterilmemesine yol açabileceği uyarısını da yapıyor (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Pratikte ROAS'ı en çok etkileyen kararlar ise şunlar:</p>
<ul>
<li><strong>Ürün ve teklif:</strong> Fiyat, kargo ücreti ve iade koşulları reklamdan önce dönüşüm oranını belirler.</li>
<li><strong>Doğru kampanya hedefi:</strong> Satış istiyorsanız trafik ya da etkileşim hedefiyle değil, satış hedefiyle kampanya kurun.</li>
<li><strong>Kitle sıcaklığı:</strong> Sitenizi ziyaret etmiş ya da sepete ürün eklemiş kişilere gösterilen reklamların ROAS'ı, sizi hiç tanımayan kişilere gösterilenlerden genellikle farklıdır. İkisini ayrı değerlendirin.</li>
<li><strong>Ürün kataloğu:</strong> Çok ürünlü mağazalarda, kişinin baktığı ürünü otomatik gösteren katalog reklamları önemli bir araçtır; kurulumunu [[post:katalog|Meta katalog reklamı nasıl yapılır]] rehberimizde anlattık.</li>
</ul>
<h2>ROAS'a bakarken en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Yalnızca ROAS'a bakıp kâr marjını hesaba katmamak.</li>
<li>Yeniden hedefleme kampanyasının yüksek ROAS'ına bakıp tüm bütçeyi oraya kaydırmak. Bu kitle, yeni ziyaretçi gelmezse zamanla küçülür.</li>
<li>Birkaç günlük veriye bakıp kampanyayı kapatmak; satışların bir kısmı reklamı gördükten günler sonra gelir.</li>
<li>Ölçümü doğrulamadan Meta'daki rakamı kesin gerçek kabul etmek.</li>
</ul>
<h2>ROAS'ınızı birlikte inceleyelim mi?</h2>
<p>Hiçbir ajans belirli bir ROAS'ı garanti edemez; ama doğru ölçüm, doğru hedef ve kâr marjınıza göre konmuş bir başa baş çizgisiyle hangi kampanyanın gerçekten para kazandırdığını görmek mümkündür. Piksel, Dönüşüm API, katalog ve yeniden hedefleme kurulumunu sizin için yapmamızı isterseniz [[services|e-ticaret büyüme ve Meta reklam yönetimi hizmetlerimize]] göz atabilirsiniz.</p>
""",
    "faq": [
      ("ROAS nedir?", "ROAS (return on ad spend), reklama harcadığınız her 1 TL karşılığında ne kadar satış elde ettiğinizi gösteren orandır. Reklamlardan gelen satış tutarı reklam harcamasına bölünerek bulunur."),
      ("ROAS nasıl hesaplanır?", "ROAS = reklamlardan gelen satış tutarı ÷ reklam harcaması. Örneğin 5.000 TL harcama ile 20.000 TL satış elde ettiyseniz ROAS 4, yani %400'dür."),
      ("İyi bir ROAS kaç olmalı?", "Herkese uyan bir rakam yoktur. Önce başa baş ROAS'ı hesaplayın: 1 ÷ brüt kâr marjı. Marjınız %25 ise başa baş ROAS 4'tür; bunun altındaki ROAS ciro getirse de zarar ettirir."),
      ("Meta'daki ROAS neden kendi satış rakamımla tutmuyor?", "Meta yalnızca ölçebildiği ve reklama atfettiği satışları sayar. Eksik piksel kurulumu, satın alma değerinin gönderilmemesi ve ilişkilendirme ayarları farkın en sık sebepleridir."),
      ("ROAS ile ROI arasındaki fark nedir?", "ROAS ciroyu reklam harcamasıyla karşılaştırır; ROI ise maliyetler düşüldükten sonraki kârı toplam yatırımla karşılaştırır. Bu yüzden ROAS yüksek olduğu hâlde ROI negatif olabilir."),
    ],
  },
  "en": {
    "slug": "what-is-roas-meta-ads",
    "title": "What is ROAS and how do you calculate it for Meta ads?",
    "desc": "What is ROAS and how do you calculate it? Read return on ad spend correctly, work out your break-even ROAS from your margin, and see what moves ROAS on Meta.",
    "answer": "ROAS (return on ad spend) is the revenue your ads bring in divided by what you spent on them: spend $1,000 and make $4,000 in sales and your ROAS is 4. A high ROAS isn't the same as profit, though; work out your break-even ROAS from your gross margin and make sure Meta is measuring your sales accurately before you act on the number.",
    "body": """
<p>One line we hear a lot from e-commerce owners is: “Ads Manager says my ROAS is 3, but I'm not making any money.” ROAS is popular because it sums up an ad's effect on sales in one number, and that's exactly why it leads to so many bad decisions when it's misread. Below we cover what ROAS is, how to calculate it, what break-even looks like for your business, and what affects the number on Meta.</p>
<h2>What is ROAS?</h2>
<p>ROAS stands for return on ad spend: how much revenue (conversion value) you get back for every dollar you spend on ads. Google Ads defines target ROAS the same way, as the average conversion value, such as revenue, you'd like to get for each dollar you spend on ads (<a href="https://support.google.com/google-ads/answer/6268637?hl=en" target="_blank" rel="noopener">Google Ads Help</a>). Meta's Ads Manager also reports a purchase ROAS metric (<a href="https://www.facebook.com/business/help/274294333328345" target="_blank" rel="noopener">Meta Business Help Center</a>).</p>
<h2>How do you calculate ROAS?</h2>
<p>The formula is simple: <strong>ROAS = revenue from ads ÷ ad spend</strong>. You can write it as a ratio (4) or a percentage (400%). Google's own example works the same way: a store aiming for $5 in sales from every $1 of ad spend has a target ROAS of 500% (<a href="https://support.google.com/google-ads/answer/6268637?hl=en" target="_blank" rel="noopener">Google Ads Help</a>).</p>
<table>
<thead><tr><th>Ad spend</th><th>Revenue from ads</th><th>ROAS</th></tr></thead>
<tbody>
<tr><td>$1,000</td><td>$2,000</td><td>2 (200%)</td></tr>
<tr><td>$1,000</td><td>$4,000</td><td>4 (400%)</td></tr>
<tr><td>$1,000</td><td>$800</td><td>0.8 (80%)</td></tr>
</tbody>
</table>
<p>These figures only illustrate the math. Keep in mind that “revenue” here is top-line sales: product costs, shipping, returns and payment fees haven't come out of it yet.</p>
<h2>How do you find your break-even ROAS?</h2>
<p>There's no universal answer to “what's a good ROAS?” because it depends on your margin. We always start by working out the lowest ROAS you can run at without losing money:</p>
<ol>
<li><strong>Find your average order value.</strong> Use the last few months of orders, excluding sales tax.</li>
<li><strong>Work out your gross margin.</strong> After product cost, shipping, packaging, payment fees and average return losses, what share of each sale do you keep?</li>
<li><strong>Calculate break-even ROAS.</strong> Break-even ROAS = 1 ÷ gross margin. With a 25% margin, break-even is 1 ÷ 0.25 = 4. A campaign at ROAS 3 brings in revenue but loses money on every sale.</li>
<li><strong>Set your target.</strong> Add the profit you want on top of break-even. If many customers buy again, you may knowingly accept close to break-even on the first order.</li>
<li><strong>Check your tracking.</strong> Compare purchases in Ads Manager with your own order system. If they're far apart, don't make budget calls based on ROAS.</li>
</ol>
<p>You can size your budget backwards with the same logic; we walk through it in [[post:reklam-butcesi|how much to spend on Meta ads]].</p>
<h2>Why doesn't Meta's ROAS match your store's numbers?</h2>
<p>Meta's ROAS is based on the sales Meta attributes to your ads, so it rarely matches your store dashboard exactly. The three causes we see most often:</p>
<ul>
<li><strong>Missing data:</strong> If purchases are only sent from the browser Pixel, ad blockers and browser restrictions stop some of them reaching Meta. We recommend also sending events server-side with the [[post:donusum-api|Meta Conversions API]].</li>
<li><strong>No purchase value:</strong> If your Purchase event doesn't include order value and currency, Meta can count sales but can't calculate ROAS.</li>
<li><strong>Attribution settings:</strong> Meta credits a sale to people who clicked or saw your ad within a set window. According to the notice shown in Ads Manager, from November 5, 2026 click results report website and in-store conversions only after link clicks; sales after likes, comments and other engagement are reported under a separate engage-through attribution (<a href="https://www.jonloomer.com/qvt/click-attribution-reporting-update/" target="_blank" rel="noopener">Jon Loomer</a>). Allow for this when comparing ROAS before and after that date.</li>
</ul>
<h2>Which Meta settings affect ROAS?</h2>
<p>Meta's developer documentation says that if return on ad spend is your primary measure of success and you can pass transaction values back to Meta, you can use value optimization with a minimum ROAS (ROAS goal) bid strategy. The same page warns that setting the floor too high can lead to under-delivery (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/bid-strategy" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>In practice, the decisions that move ROAS most are:</p>
<ul>
<li><strong>Product and offer:</strong> Price, shipping cost and return terms shape your conversion rate before any ad does.</li>
<li><strong>The right objective:</strong> If you want sales, run a sales campaign, not a traffic or engagement one.</li>
<li><strong>Audience warmth:</strong> Ads shown to site visitors or cart abandoners usually perform differently from ads shown to people who've never heard of you. Judge them separately.</li>
<li><strong>Your product catalog:</strong> For stores with many products, catalog ads that automatically show people the items they viewed are a key tool; see our [[post:katalog|Meta catalog ads setup guide]].</li>
</ul>
<h2>What are the most common ROAS mistakes?</h2>
<ul>
<li>Looking at ROAS without accounting for margin.</li>
<li>Moving the whole budget into retargeting because its ROAS looks high. Without new visitors, that audience shrinks.</li>
<li>Killing a campaign after a few days; some sales come days after someone sees the ad.</li>
<li>Treating Meta's number as the absolute truth without checking your tracking.</li>
</ul>
<h2>Want us to look at your ROAS?</h2>
<p>No agency can guarantee a particular ROAS, but with accurate tracking, the right objective and a break-even line based on your margin, you can see which campaigns actually make money. If you'd like us to set up your Pixel, Conversions API, catalog and retargeting, take a look at our [[services|e-commerce growth and Meta ad management services]].</p>
""",
    "faq": [
      ("What is ROAS?", "ROAS (return on ad spend) shows how much revenue you get for every dollar spent on ads. It's revenue from ads divided by ad spend."),
      ("How do you calculate ROAS?", "ROAS = revenue from ads ÷ ad spend. If you spent $500 and made $2,000 in sales, your ROAS is 4, or 400%."),
      ("What is a good ROAS for Meta ads?", "There's no universal number. Start with break-even ROAS: 1 ÷ gross margin. With a 25% margin, break-even is 4, and anything below that brings in revenue but loses money."),
      ("Why doesn't Meta's ROAS match my store's sales?", "Meta only counts sales it can measure and attribute to your ads. Incomplete Pixel setup, missing purchase values and attribution settings are the most common reasons for the gap."),
      ("What's the difference between ROAS and ROI?", "ROAS compares revenue with ad spend; ROI compares profit after all costs with the total investment. That's why ROAS can look high while ROI is negative."),
    ],
  },
},
{
  "key": "hesap-kisitlandi",
  "date": "2026-12-18",
  "updated": "2026-12-31",
  "minutes": 7,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["reddedildi", "gosterilmiyor", "ajans-secimi"],
  "tr": {
    "slug": "meta-reklam-hesabi-kisitlandi",
    "title": "Meta reklam hesabı kısıtlandı mı? Sebepler ve itiraz",
    "desc": "Meta reklam hesabınız kısıtlandı mı, devre dışı mı kaldı? İkisinin farkı, “reklam erişiminiz kısıtlandı” uyarısı, kısıtlamanın süresi ve itiraz adımları.",
    "answer": "Meta reklam hesabınız kısıtlandıysa önce Hesap Kalitesi ekranında hangi varlığın (reklam hesabı, kullanıcı hesabı, sayfa ya da işletme portföyü) ve hangi gerekçeyle kısıtlandığına bakın. Karar hatalıysa aynı ekrandan yeniden inceleme isteyin; kimlik doğrulaması istenirse tamamlayın. Bu sırada yeni hesap açmayın: Meta, kısıtlamadan sonra yeni işletme varlığı oluşturmayı kuralları atlatma girişimi sayar.",
    "body": """
<p>Sabah Reklam Yöneticisi'ni açıyorsunuz ve kırmızı bir uyarı: “Reklam hesabınız kısıtlandı.” Kampanyalar durmuş, yeni reklam açamıyorsunuz. Bu, tek bir reklamın reddedilmesinden farklı ve daha ciddi bir durumdur. Tek reklam reddedildiyse [[post:reddedildi|Meta reklamı reddedildiğinde ne yapmalı]] yazımız daha doğru adrestir. Bu yazı, kısıtlamanın reklam düzeyinden hesap düzeyine çıktığı durumla ilgili.</p>
<h2>Meta reklam hesabı kısıtlaması ne demek?</h2>
<p>Meta'nın reklam standartlarına göre bir işletme hesabı ya da ona bağlı bir varlık (reklam hesabı, sayfa veya kullanıcı hesabı) kısıtlanırsa, o hesap veya varlık Meta teknolojilerinde reklam vermek için kullanılamaz (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Aynı sayfada önemli bir ayrıntı daha var: Reklam verme kısıtlaması yalnızca bir kullanıcı hesabına uygulandıysa, aynı işletme portföyündeki ya da reklam hesabındaki diğer kişiler reklam vermeye devam edebilir.</p>
<p>Bu yüzden ilk iş, neyin kısıtlandığını netleştirmektir:</p>
<table>
<thead><tr><th>Kısıtlanan</th><th>Ne olur?</th><th>İlk adım</th></tr></thead>
<tbody>
<tr><td>Tek reklam</td><td>Yalnızca o reklam yayına girmez</td><td>Reklamı düzeltin ya da yeniden inceleme isteyin</td></tr>
<tr><td>Reklam hesabı</td><td>O hesaptaki reklamlar durur</td><td>Hesap Kalitesi'nde gerekçeyi okuyun</td></tr>
<tr><td>Kullanıcı hesabı</td><td>O kişi reklam veremez, ekipteki diğerleri verebilir</td><td>Kişisel hesabın durumunu inceleyin</td></tr>
<tr><td>İşletme portföyü</td><td>Portföydeki varlıklarla reklam verilemez</td><td>Portföy düzeyindeki gerekçeyi inceleyin</td></tr>
</tbody>
</table>
<h2>Reklam hesabı kısıtlandı mı, devre dışı mı bırakıldı? Fark nedir?</h2>
<p>Reklam Yöneticisi'nde ve Meta'nın sayfalarında iki farklı ifade görürsünüz: “kısıtlandı” ve “devre dışı bırakıldı”. Meta'nın hesap kısıtlamalarını anlatan sayfasında “kısıtlama”, belirli özelliklerin belirli bir süre kullanılamaması için; “devre dışı bırakma” ise ihlaller tekrarlandığında hesabın kapatılması için kullanılıyor (<a href="https://transparency.meta.com/en-us/enforcement/taking-action/restricting-accounts" target="_blank" rel="noopener">Meta Şeffaflık Merkezi: hesapları kısıtlama</a>). Reklam standartlarında da kurallara uyulmamasının sonuçları arasında verilen reklamların iptali ve hesabın sonlandırılması sayılıyor (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Pratikte şöyle düşünebilirsiniz:</p>
<table>
<thead><tr><th></th><th>Kısıtlanan hesap</th><th>Devre dışı bırakılan hesap</th></tr></thead>
<tbody>
<tr><td>Ne anlama gelir?</td><td>Hesap ya da kişi, reklam verme gibi belirli bir özelliği kullanamaz</td><td>Hesap kapatılmıştır; o hesapla reklam verilemez</td></tr>
<tr><td>Genellikle neden olur?</td><td>Bir politika ihlali, doğrulama ihtiyacı ya da şüpheli etkinlik</td><td>Tekrarlanan ya da ağır ihlaller</td></tr>
<tr><td>Ne yapmalı?</td><td>Hesap Kalitesi'nde gerekçeyi okuyup yeniden inceleme istemek</td><td>Karar hatalıysa yine Hesap Kalitesi'nden inceleme istemek</td></tr>
</tbody>
</table>
<p>Ekranda hangi ifadeyi görürseniz görün, izlenecek yol aynıdır: neyin, hangi gerekçeyle etkilendiğini bulmak ve itirazı doğru varlık için göndermek.</p>
<h2>“Reklam erişiminiz kısıtlandı” uyarısı ne demek?</h2>
<p>Bu uyarı genellikle reklam hesabının değil, sizin kişisel Facebook hesabınızın reklam vermekten kısıtlandığını gösterir. Meta'ya göre bir kullanıcı hesabı bir işletme hesabında ya da reklam hesabında reklam vermekten kısıtlanırsa, bu hesapların diğer üyeleri reklam vermeye devam edebilir (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Yani reklam hesabınız sağlam olabilir; sorun, hesabı yöneten kişinin profilindedir. Bu durumda yapılacaklar:</p>
<ol>
<li>Kişisel hesabınızın Hesap Durumu ve Hesap Kalitesi ekranlarında kısıtlamanın gerekçesine bakın.</li>
<li>Karar hatalıysa kişisel hesap için yeniden inceleme isteyin; kimlik doğrulaması istenirse tamamlayın.</li>
<li>Bu arada reklamların durmaması için işletme portföyünde yönetici yetkisi olan, kısıtlaması olmayan ikinci bir ekip üyesi bulunsun. Bunu kısıtlamadan önce ayarlamak en güvenli yoldur.</li>
</ol>
<h2>Meta reklam hesabını neden kısıtlar?</h2>
<p>Meta, politikaları ihlal eden bir reklam hesabı, sayfa, kullanıcı hesabı ya da işletme hesabı bulduğunda ihlalin türüne ve ciddiyetine göre reklam verme kısıtlaması uygulayabileceğini; ağır ya da tekrarlayan ihlallerde reklamı reddetmenin ötesine geçebileceğini yazıyor (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/violating-content" target="_blank" rel="noopener">Meta Reklam Standartları: ihlal içeren içerik</a>). Pratikte gördüğümüz başlıca sebepler şunlar:</p>
<ul>
<li><strong>Tekrarlanan reklam retleri:</strong> Aynı politikaya takılan reklamları küçük değişikliklerle defalarca yüklemek.</li>
<li><strong>Doğrulama sinyalleri:</strong> Meta, reklam içeriğinde olası yanıltma, şüpheli etkinlik ya da sahte davranış işareti görürse doğrulama süreci isteyebilir (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Reklam hesaplarının gerçek bir işletme ya da kişiyle ilişkili olması gerekir.</li>
<li><strong>Kuralları atlatma girişimi:</strong> Aynı ihlalli reklamı birden fazla hesapta yayınlamak ya da kısıtlanmış bir hesabın yerine yenisini açmak (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/evading-enforcement" target="_blank" rel="noopener">Meta Reklam Standartları: denetimden kaçınma</a>).</li>
<li><strong>Kişisel hesap sorunları:</strong> Reklam hesabına bağlı yöneticinin kişisel hesabı kısıtlanmışsa reklam tarafı da etkilenebilir.</li>
</ul>
<h2>Kısıtlamanın sebebini nerede görürsünüz?</h2>
<p>Meta'nın reklam standartları, hatalı olduğunu düşündüğünüz bir kısıtlama için yeniden incelemenin Hesap Kalitesi ekranından istendiğini belirtiyor. Bu ekranda kısıtlanan varlıkları ve gerekçeleri bir arada görürsünüz. Meta'nın yardım merkezinde reklam verme kısıtlaması olan hesaplar (<a href="https://www.facebook.com/business/help/975570072950669" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>) ve devre dışı bırakılan reklam hesapları (<a href="https://www.facebook.com/business/help/968402779873601" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>) için ayrı sorun giderme sayfaları da bulunuyor.</p>
<h2>Kısıtlanan reklam hesabı için nasıl itiraz edilir?</h2>
<ol>
<li><strong>Gerekçeyi not edin.</strong> Hesap Kalitesi'nde hangi varlığın, hangi politika nedeniyle kısıtlandığını yazın.</li>
<li><strong>Son reklamlarınızı gözden geçirin.</strong> Reddedilen reklamları, açılış sayfalarını ve hedeflemeyi bu politikaya göre kontrol edin. Gerçek bir ihlal varsa önce onu düzeltin.</li>
<li><strong>Yeniden inceleme isteyin.</strong> Kararın hatalı olduğunu düşünüyorsanız Hesap Kalitesi'ndeki ilgili varlık için inceleme talebi gönderin.</li>
<li><strong>Doğrulama istenirse tamamlayın.</strong> İşletme ya da kimlik doğrulaması istenirse bilgileri işletmenizin resmî kayıtlarıyla tutarlı girin.</li>
<li><strong>Bekleyin ve kayıt tutun.</strong> Talebin tarihini ve ekran görüntülerini saklayın; aynı talebi üst üste göndermeyin.</li>
</ol>
<h2>Meta reklam kısıtlaması ne kadar sürer?</h2>
<p>Meta, reklam verme kısıtlamaları için herkese uygulanan sabit bir süre yayımlamıyor. Topluluk Standartları ihlallerinde Facebook'ta bir “ihlal puanı” sistemi var: ilk ihlal çoğunlukla yalnızca uyarıdır; ihlaller biriktikçe içerik oluşturma kısıtlamaları 1, 3, 7 ve 30 güne kadar uzar. Aynı sayfaya göre ağır politikalarda ilk ihlalden itibaren belirli süreler boyunca reklam oluşturma kısıtlaması gelebilir, ihlaller tekrarlandığında ise hesap devre dışı bırakılır (<a href="https://transparency.meta.com/en-us/enforcement/taking-action/restricting-accounts" target="_blank" rel="noopener">Meta Şeffaflık Merkezi</a>). Meta, Hesap Durumu ekranında kısıtlamaların ne kadar süreceğini görebileceğinizi belirtiyor; bu yüzden tahmin yürütmek yerine önce oraya bakın.</p>
<p>Reklam hesabı düzeyindeki kısıtlamalarda ise süre çoğu zaman itirazın sonucuna bağlıdır: inceleme sonunda karar kaldırılırsa reklamlar yeniden açılabilir; kaldırılmazsa kısıtlama sürer. Meta, itiraz incelemeleri için bir süre taahhüt etmiyor. Bu belirsizlik yüzünden kampanya takviminizi, özellikle kayıt dönemi ya da kampanya haftası gibi kritik dönemlerde, olası bir kısıtlamayı hesaba katarak planlamanızı öneriyoruz.</p>
<h2>Beklerken neleri yapmamalısınız?</h2>
<p>En sık yapılan hata, kısıtlama gelir gelmez yeni bir reklam hesabı ya da yeni bir işletme portföyü açmaktır. Meta, daha önce politika ihlali nedeniyle kısıtlanan varlıkların yerine yeni işletme varlıkları oluşturmayı açıkça yasaklıyor ve bunu yapan reklamverenlerin reklam verme kısıtlamasıyla karşılaşabileceğini yazıyor (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/evading-enforcement" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Başkasının hesabını ödünç almak da aynı riski taşır. Kısıtlama devam ederken bir ajansla çalışmayı düşünüyorsanız, ajansın kendi hesabından reklam açması yerine sizin varlıklarınıza iş ortağı olarak erişmesi gerekir; erişimin nasıl verildiğini [[post:ajans-secimi|Meta reklam ajansı nasıl seçilir]] yazımızda anlattık.</p>
<h2>Meta kısıtlama sürecinde neyi değiştirmeli?</h2>
<p>Bu konu yalnızca reklamverenlerin şikâyeti değil. Meta'nın bağımsız Gözetim Kurulu (Oversight Board), Haziran 2026'da yayımladığı bir kararda hesap kapatmalarında yeterli şeffaflık ve itiraz desteği olmadığını belirtti; ihlal anında hangi kuralın çiğnendiğini, yaptırımı ve itiraz seçeneklerini gösteren açık bildirimler önerdi (<a href="https://techcrunch.com/2026/06/04/metas-oversight-board-says-account-bans-lack-due-process-transparency/" target="_blank" rel="noopener">TechCrunch</a>). Bu öneriler bağlayıcı bir süre içermiyor; bugün için en güvenilir yol hâlâ Hesap Kalitesi'ndeki gerekçe ve inceleme talebidir.</p>
<h2>Hesabı kısıtlamadan korumak için ne yapabilirsiniz?</h2>
<ul>
<li>Reddedilen reklamı aynen kopyalayıp yeniden yüklemeyin; önce gerekçeyi düzeltin.</li>
<li>Reklam hesabını ve sayfayı kendi işletme portföyünüzde tutun, ekipteki herkesin kişisel hesabında iki adımlı doğrulamayı açın.</li>
<li>Sektörünüze özel kuralları (yaş sınırı, özel reklam kategorisi) kampanyayı kurmadan önce kontrol edin.</li>
<li>Kesin sonuç vaadi, gerçek olmayan indirim ve kişisel özellik ima eden metinlerden kaçının.</li>
</ul>
<p>Hesap açık olduğu hâlde reklamlar gösterilmiyorsa sorun kısıtlama olmayabilir; [[post:gosterilmiyor|reklam aktif ama gösterilmiyorsa bakılacak 7 sebebi]] kontrol edin.</p>
<h2>Ne zaman destek almalısınız?</h2>
<p>Gerekçe anlaşılır değilse ya da itirazınız reddedildiyse [[contact|bize yazın, hesabınızı birlikte inceleyelim]]; kısıtlamayı kimse garantiyle kaldıramaz, ama gerekçeyi doğru okumak ve tekrarlamamak elinizdedir. [[services|Meta reklam yönetimi hizmetimizi]] inceleyebilir, politikaları kendi hesabınızda öğrenmek isterseniz [[training|canlı Meta reklam eğitimimize]] katılabilirsiniz.</p>
""",
    "faq": [
      ("Meta reklam hesabım neden kısıtlandı?", "Meta, politikaları ağır ya da tekrar eden biçimde ihlal eden hesaplara reklam verme kısıtlaması uygulayabilir. Tekrarlanan reklam retleri, doğrulama gerektiren şüpheli etkinlik ve kısıtlanan bir hesabın yerine yenisini açmak en sık sebepler arasındadır. Kesin gerekçe Hesap Kalitesi ekranında yazar."),
      ("Kısıtlanan Facebook reklam hesabı için nasıl itiraz edilir?", "Hesap Kalitesi ekranında kısıtlanan varlığı bulup yeniden inceleme isteyin. Gerçek bir ihlal varsa önce reklamı ya da açılış sayfasını düzeltin; doğrulama istenirse işletme bilgilerinizi resmî kayıtlarla tutarlı girin."),
      ("Hesabım kısıtlandıysa yeni reklam hesabı açabilir miyim?", "Önerilmez. Meta, politika ihlali nedeniyle kısıtlanan varlıkların yerine yeni işletme varlığı oluşturmayı denetimden kaçınma sayar ve bu da yeni kısıtlamalara yol açabilir."),
      ("Kişisel hesabım kısıtlandı, ekibim reklam verebilir mi?", "Meta'nın reklam standartlarına göre kısıtlama yalnızca bir kullanıcı hesabına uygulandıysa, aynı işletme portföyündeki ya da reklam hesabındaki diğer kişiler reklam vermeye devam edebilir."),
      ("Kısıtlanan hesap ile devre dışı bırakılan hesap arasındaki fark nedir?", "Kısıtlamada hesap ya da kişi, reklam verme gibi belirli bir özelliği kullanamaz. Devre dışı bırakmada ise hesap, genellikle tekrarlanan ihlaller sonrasında kapatılır. İki durumda da karar hatalıysa Hesap Kalitesi ekranından yeniden inceleme istenir."),
      ("Meta reklam kısıtlaması ne kadar sürer?", "Meta, reklam kısıtlamaları için sabit bir süre yayımlamıyor. Kısıtlamanın ne kadar süreceği Hesap Durumu ekranında görünür; reklam hesabı kısıtlamalarında süre çoğunlukla yeniden incelemenin sonucuna bağlıdır."),
    ],
  },
  "en": {
    "slug": "facebook-ad-account-restricted",
    "title": "Facebook ad account restricted or disabled? What to do",
    "desc": "Facebook ad account restricted or disabled? Restricted vs disabled, what “your advertising access is restricted” means, how long it lasts and how to appeal.",
    "answer": "If your Meta ad account is restricted, open Account Quality first and check which asset (ad account, user account, Page or business portfolio) was restricted and why. If the decision is wrong, request a review from the same screen and complete any verification Meta asks for. Don't open a new account in the meantime: Meta treats creating new business assets after a restriction as evading enforcement.",
    "body": """
<p>You open Ads Manager and see a red banner: your ad account is restricted. Campaigns have stopped and you can't launch new ads. That's a different, more serious situation than a single rejected ad. If only one ad was rejected, our guide on [[post:reddedildi|what to do when a Facebook ad is rejected]] is the better place to start. This one is about restrictions that move from the ad to the account.</p>
<h2>What does a restricted ad account mean?</h2>
<p>Under Meta's Advertising Standards, if a Business Account or one of its assets (ad account, Page or user account) is restricted, it can't be used to advertise across Meta's technologies (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a>). The same page adds a useful detail: if only a user account is restricted from advertising, other members of the Business Account or ad account may still be able to advertise.</p>
<p>So the first job is to pin down what was restricted:</p>
<table>
<thead><tr><th>Restricted</th><th>What happens</th><th>First step</th></tr></thead>
<tbody>
<tr><td>A single ad</td><td>Only that ad won't run</td><td>Fix it or request another review</td></tr>
<tr><td>Ad account</td><td>Ads in that account stop</td><td>Read the reason in Account Quality</td></tr>
<tr><td>User account</td><td>That person can't advertise; teammates may still advertise</td><td>Check the personal account's status</td></tr>
<tr><td>Business portfolio</td><td>Its assets can't be used for ads</td><td>Review the portfolio-level reason</td></tr>
</tbody>
</table>
<h2>Restricted vs disabled ad account: what's the difference?</h2>
<p>You'll see two words in Ads Manager and in Meta's notices: “restricted” and “disabled”. On Meta's page about restricting accounts, a restriction means losing access to specific features for a period of time, while disabling is what happens to an account after repeated violations (<a href="https://transparency.meta.com/en-us/enforcement/taking-action/restricting-accounts" target="_blank" rel="noopener">Meta Transparency Center: restricting accounts</a>). Meta's Advertising Standards also list cancellation of your ads and termination of your account among the possible consequences of not complying (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a>). In practice:</p>
<table>
<thead><tr><th></th><th>Restricted account</th><th>Disabled account</th></tr></thead>
<tbody>
<tr><td>What it means</td><td>The account or person can't use a specific feature, such as advertising</td><td>The account has been shut down and can't run ads</td></tr>
<tr><td>Typical cause</td><td>A policy violation, a verification request or suspicious activity</td><td>Repeated or severe violations</td></tr>
<tr><td>What to do</td><td>Read the reason in Account Quality and request a review</td><td>If you think it's a mistake, request a review in Account Quality too</td></tr>
</tbody>
</table>
<p>Whichever word you see, the route is the same: find out what was affected and why, and send the review request for the right asset.</p>
<h2>“Your advertising access is restricted”: what does it mean?</h2>
<p>This message usually means your personal Facebook account has been restricted from advertising, not the ad account itself. Meta says that if a user account is restricted from advertising on a Business Account or ad account, other members of those accounts may still be able to advertise (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a>). Your ad account may be perfectly healthy; the problem sits with the profile that manages it. What to do:</p>
<ol>
<li>Open Account Status and Account Quality for your personal account and read the reason.</li>
<li>If the decision is wrong, request a review for your user account and complete identity verification if asked.</li>
<li>Make sure a second team member with admin access and no restriction is in your business portfolio, so ads can keep running. Setting this up before anything goes wrong is the safest option.</li>
</ol>
<h2>Why does Meta restrict ad accounts?</h2>
<p>Meta says that when an ad account, Page, user account or Business Account violates its policies, the advertiser may face advertising restrictions depending on the type and severity of the violation, and that for severe or repeated violations it can go beyond rejecting ads (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/violating-content" target="_blank" rel="noopener">Meta Advertising Standards: violating content</a>). The causes we run into most:</p>
<ul>
<li><strong>Repeated rejections:</strong> re-uploading ads that hit the same policy with minor tweaks.</li>
<li><strong>Verification signals:</strong> if Meta detects possible misrepresentation, suspicious activity or inauthentic behavior, it may ask you to complete verification, and ad accounts must be tied to a legitimate business or individual (<a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a>).</li>
<li><strong>Evading enforcement:</strong> running the same violating ads across several assets, or replacing a restricted account with a new one (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/evading-enforcement" target="_blank" rel="noopener">Meta Advertising Standards: evading enforcement</a>).</li>
<li><strong>Personal account problems:</strong> if the admin's own profile is restricted, the ad side can be affected too.</li>
</ul>
<h2>Where do you see the reason?</h2>
<p>Meta's standards say a review of a restriction you believe is wrong is requested in Account Quality, which lists restricted assets and their reasons in one place. Meta's Help Center also has troubleshooting pages for accounts with advertising restrictions (<a href="https://www.facebook.com/business/help/975570072950669" target="_blank" rel="noopener">Meta Business Help Center</a>) and for disabled ad accounts (<a href="https://www.facebook.com/business/help/968402779873601" target="_blank" rel="noopener">Meta Business Help Center</a>).</p>
<h2>How do you appeal a restricted ad account?</h2>
<ol>
<li><strong>Write down the reason.</strong> Note which asset was restricted and under which policy.</li>
<li><strong>Review your recent ads.</strong> Check rejected ads, landing pages and targeting against that policy, and fix any real violation first.</li>
<li><strong>Request a review.</strong> If you believe the decision is wrong, submit a review request for that asset in Account Quality.</li>
<li><strong>Complete verification if asked.</strong> Enter business or identity details that match your official records.</li>
<li><strong>Wait and keep records.</strong> Save the date and screenshots, and don't send the same request over and over.</li>
</ol>
<h2>How long does a Facebook advertising restriction last?</h2>
<p>Meta doesn't publish one fixed duration for advertising restrictions. For Community Standards violations, Facebook uses a strike system: the first strike is usually just a warning, and as strikes add up, content-creation restrictions grow to 1, 3, 7 and 30 days. The same page says that for more severe policies you may be restricted from creating ads for set periods starting on your first strike, and that repeated violations lead to the account being disabled (<a href="https://transparency.meta.com/en-us/enforcement/taking-action/restricting-accounts" target="_blank" rel="noopener">Meta Transparency Center</a>). Meta also says Account Status shows your restrictions and how long they'll last, so check there before guessing.</p>
<p>For ad account restrictions, the length usually depends on your review: if the decision is reversed, ads can run again; if not, the restriction stays. Meta doesn't commit to a timeframe for these reviews, so if you have a critical period coming up, such as an enrollment window or a big sale, plan your campaign calendar with that risk in mind.</p>
<h2>What should you avoid while you wait?</h2>
<p>The most common mistake is opening a new ad account or business portfolio as soon as the restriction lands. Meta explicitly lists “attempt to create new business assets after we've restricted business assets previously for policy violations” as something advertisers can't do, and says it can lead to advertising restrictions (<a href="https://transparency.meta.com/policies/ad-standards/business-assets/evading-enforcement" target="_blank" rel="noopener">Meta Advertising Standards</a>). Borrowing someone else's account carries the same risk. If you're bringing in an agency, it should get partner access to your assets rather than run ads from its own account; we explain how in [[post:ajans-secimi|how to choose a Facebook ads agency]].</p>
<h2>Is Meta changing how restrictions work?</h2>
<p>Advertisers aren't the only ones asking for clarity. In June 2026, Meta's independent Oversight Board said account deactivations lacked transparency and appeal support, and recommended clear notices at the time of a violation showing the rule, the penalty and the appeal options (<a href="https://techcrunch.com/2026/06/04/metas-oversight-board-says-account-bans-lack-due-process-transparency/" target="_blank" rel="noopener">TechCrunch</a>). Those recommendations come with no deadline, so for now the reason in Account Quality and a review request remain your best route.</p>
<h2>How can you keep your account from being restricted?</h2>
<ul>
<li>Don't duplicate and re-upload a rejected ad; fix the reason first.</li>
<li>Keep the ad account and Page in your own business portfolio, and turn on two-factor authentication for everyone on the team.</li>
<li>Check industry rules such as age limits and special ad categories before you build the campaign.</li>
<li>Avoid guaranteed results, fake discounts and copy that implies personal attributes.</li>
</ul>
<p>If the account is fine but ads still aren't running, it may not be a restriction at all; work through [[post:gosterilmiyor|why a Facebook ad is active but not delivering]].</p>
<h2>When should you get help?</h2>
<p>If the reason is unclear or your appeal was turned down, [[contact|get in touch and we'll go through the account with you]]. Nobody can guarantee a restriction will be lifted, but reading the reason correctly and not repeating it is in your hands. See our [[services|Meta ads management service]], or learn the policies on your own account in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Why was my Meta ad account restricted?", "Meta can restrict accounts that violate its policies severely or repeatedly. Repeated ad rejections, suspicious activity that triggers verification and replacing a restricted account with a new one are among the most common causes. The exact reason is shown in Account Quality."),
      ("How do I appeal a restricted Facebook ad account?", "Find the restricted asset in Account Quality and request a review. If there's a real violation, fix the ad or landing page first; if verification is requested, enter business details that match your official records."),
      ("Can I open a new ad account if mine is restricted?", "It's not a good idea. Meta treats creating new business assets after a policy restriction as evading enforcement, which can lead to further restrictions."),
      ("My personal account is restricted. Can my team still run ads?", "According to Meta's Advertising Standards, if only a user account is restricted from advertising, other members of the Business Account or ad account may still be able to advertise."),
      ("What's the difference between a restricted and a disabled ad account?", "A restricted account or person can't use a specific feature, such as advertising. A disabled account has been shut down, usually after repeated violations. In both cases, if you think the decision is wrong, request a review in Account Quality."),
      ("How long does a Facebook advertising restriction last?", "Meta doesn't publish a fixed duration for advertising restrictions. Account Status shows how long a restriction will last, and for ad account restrictions the outcome usually depends on your review request."),
    ],
  },
},
{
  "key": "ajans-secimi",
  "date": "2026-12-16",
  "minutes": 7,
  "cat": ("Başlangıç", "Basics"),
  "related": ["reklam-butcesi", "one-cikar", "yeniden-hedefleme"],
  "tr": {
    "slug": "meta-reklam-ajansi-nasil-secilir",
    "title": "Meta reklam ajansı nasıl seçilir? Sormanız gereken 9 soru",
    "desc": "Meta reklam ajansı nasıl seçilir? Hesap sahipliği, erişim, ölçüm, raporlama ve ücret için sormanız gereken 9 soru, uyarı işaretleri ve ajans-eğitim farkı.",
    "answer": "Meta reklam ajansı seçerken önce reklam hesabının ve pikselin kimin adına olacağını, hangi sonucun nasıl ölçüleceğini ve ücretin reklam bütçesinden ayrı gösterilip gösterilmediğini sorun. İyi bir ajans şifrenizi istemeden iş ortağı erişimiyle çalışır, harcamayı ve sonuç maliyetini açıkça raporlar ve kesin satış garantisi vermez.",
    "body": """
<p>Facebook ve İnstagram reklamlarını bir ajansa bırakmak istiyorsunuz ama teklifler birbirine benziyor: herkes “uzman ekip” ve “yüksek dönüşüm” diyor. Baştan söyleyelim: biz de bir Meta reklam ajansıyız, yani bu konuda tarafsız değiliz. Bu yüzden aşağıda “bizi seçin” demek yerine, bize de başka bir ajansa da sorabileceğiniz soruları ve doğru cevabın nasıl görünmesi gerektiğini yazdık.</p>
<h2>Meta reklam ajansı ne iş yapar?</h2>
<p>Bir Meta reklam ajansı; kampanya hedefini ve kitleyi belirler, reklam metni ile görsellerin yönünü çizer, piksel ve dönüşüm ölçümünü kurar, kampanyaları yayına alır, sonuçlara göre düzenler ve raporlar. Teklifleri karşılaştırırken bu işlerden hangilerinin dahil olduğuna tek tek bakın. Bazı teklifler yalnızca reklamı yayına almayı kapsar; görsel üretimi, ölçüm kurulumu ya da açılış sayfası ayrı ücretlendirilebilir.</p>
<h2>Ajansa sormanız gereken 9 soru nedir?</h2>
<ol>
<li><strong>Reklam hesabı kimin adına olacak?</strong> Doğru cevap: sizin. Reklam hesabı, piksel ve kitleler sizin işletme portföyünüzde durmalı; ajans bunlara erişmeli.</li>
<li><strong>Hesabıma nasıl erişeceksiniz?</strong> Şifre istenmesi bir uyarı işaretidir. Meta'nın bunun için iş ortağı erişimi var; ayrıntısı aşağıda.</li>
<li><strong>Hangi sonuç için çalışacağız?</strong> Cevap “daha çok görünürlük” değil; mesaj, form, randevu ya da satış gibi sayılabilir bir sonuç olmalı.</li>
<li><strong>Bu sonucu nasıl ölçeceksiniz?</strong> İnternet sitesinden satış yapıyorsanız cevapta pikselin ve [[post:donusum-api|Meta Dönüşüm API kurulumunun]] geçmesini bekleyin.</li>
<li><strong>Raporda neleri göreceğim?</strong> En azından harcama, sonuç sayısı ve sonuç başına maliyet. Yalnızca gösterim ve beğeni içeren bir rapor, reklamın işe yarayıp yaramadığını söylemez.</li>
<li><strong>Hizmet ücreti ile reklam bütçesi ayrı mı?</strong> Teklifte ikisi ayrı satırlarda olmalı. Meta'ya giden tutarı kendi hesabınızda görebilmelisiniz.</li>
<li><strong>Reklam metnini ve görselleri kim hazırlayacak?</strong> Sizden ne bekleneceğini ve yayından önce onayınızın alınıp alınmayacağını netleştirin.</li>
<li><strong>Hesabımla kim ilgilenecek?</strong> Satış görüşmesini yapan kişiyle hesabı yöneten kişi farklı olabilir. Sorularınıza kimin, ne kadar sürede döneceğini öğrenin.</li>
<li><strong>Ayrılırsak ne olur?</strong> Sözleşme süresini, fesih koşulunu ve reklamların, kitlelerin, verilerin sizde kalıp kalmayacağını yazılı görün.</li>
</ol>
<h2>Reklam hesabına ajans erişimi nasıl verilir?</h2>
<p>Meta'nın geliştirici dokümanı iki durumu ayırır: bir işletme bir varlığın ya sahibidir ya da ona ajans olarak erişir; ajans, başka bir işletmeye ait varlıkları yönetebilen işletmedir (<a href="https://developers.facebook.com/docs/business-management-apis/business-asset-management/" target="_blank" rel="noopener">Meta for Developers</a>). Yani ajansın reklamlarınızı yönetebilmesi için hesabın sahibi olması gerekmez.</p>
<p>Uygulamada ajansı işletme portföyünüze iş ortağı olarak ekler ve yalnızca gereken varlıkları paylaşırsınız: reklam hesabı, sayfa, piksel ve varsa katalog (<a href="https://www.facebook.com/business/help/1717412048538897" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Erişim görev bazında verilir; örneğin reklam verme ve sonuçları inceleme yetkileri ayrı ayrı tanımlanabilir. Aynı dokümantasyona göre yalnızca ajans olarak erişen bir işletme, o varlığı başkasına açamaz ve ajans erişimi sonradan kaldırılabilir (<a href="https://developers.facebook.com/docs/business-management-apis/business-asset-management/guides/business-to-business" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Hesap ajansın portföyünde açılırsa ilişki bittiğinde geçmiş veriler, kitleler ve piksel için ajansa bağlı kalırsınız. Bu yüzden sahiplik konusunu ilk gün netleştirin.</p>
<h2>Ajans teklifinde hangi maliyetler olmalı?</h2>
<p>Teklifleri yalnızca aylık ücrete göre karşılaştırmayın. Şu kalemleri ayrı ayrı isteyin:</p>
<table>
<thead><tr><th>Kalem</th><th>Kime ödenir?</th><th>Ne sormalısınız?</th></tr></thead>
<tbody>
<tr><td>Reklam bütçesi</td><td>Meta'ya</td><td>Harcamayı kendi hesabımda görebilecek miyim?</td></tr>
<tr><td>Konum ücreti</td><td>Meta'ya</td><td>Teklifteki bütçeye dahil mi, üzerine mi eklenecek?</td></tr>
<tr><td>Yönetim ücreti</td><td>Ajansa</td><td>Sabit mi, bütçenin yüzdesi mi? Neleri kapsıyor?</td></tr>
<tr><td>Kurulum ve kreatif</td><td>Ajansa</td><td>Tek seferlik mi, her ay mı? Kaç görsel ya da video dahil?</td></tr>
</tbody>
</table>
<p>Konum ücreti 2026'nın yeni kalemi: Meta, bazı ülkelerdeki kişilere gösterilen reklamlar için kampanya bütçesinden ayrı bir ücret yansıtıyor (<a href="https://www.facebook.com/business/help/1238737454289085" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi: konum ücretleri</a>). Habere göre Meta, reklamverenlere gönderdiği e-postada Türkiye'de gösterilen reklamlar için bu oranın 1 Ocak 2027'den itibaren %5'ten %2,5'e ineceğini bildirdi (<a href="https://n24.com.tr/sektorel/meta-turkiyede-reklam-konum-ucretini-yariya-indiriyor" target="_blank" rel="noopener">N24</a>). Ocak ve sonrası için teklif alıyorsanız hesabın yeni orana göre yapıldığını kontrol edin. Bütçenin kendisini nasıl belirleyeceğinizi [[post:reklam-butcesi|Meta reklam bütçesi hesaplama rehberimizde]] anlattık.</p>
<h2>Meta Business Partner rozeti şart mı?</h2>
<p>Meta, Business Partner programındaki şirketleri işletmelerin büyümesine yardımcı olan firmalar olarak tanıtıyor ve koşulları sağlayanlara rozet veriyor; uygunluk kriterleri çözüm türüne göre değişiyor (<a href="https://www.facebook.com/business/marketing-partners" target="_blank" rel="noopener">Meta for Business</a>). Rozet olumlu bir işarettir ama tek başına sizin sektörünüzde iyi iş çıkarılacağı anlamına gelmez; olmaması da ajansın yetersiz olduğunu göstermez. Yukarıdaki dokuz sorunun cevabı daha belirleyicidir.</p>
<h2>Hangi vaatler uyarı işaretidir?</h2>
<ul>
<li><strong>Kesin satış ya da getiri garantisi:</strong> Sonuç; teklifinize, fiyatınıza, rekabete ve mesajlara dönüş hızınıza da bağlıdır. Bunu kimse önceden garanti edemez.</li>
<li><strong>Hesabınızı görmeden verilen reçete:</strong> Mevcut kampanyalara bakmadan “bütçeyi ikiye katlayın” diyen bir teklif tahmine dayanır.</li>
<li><strong>Bağlamı olmayan ekran görüntüleri:</strong> Hangi dönem, hangi bütçe ve hangi sektör olduğu bilinmeyen sonuçlar karşılaştırma için yeterli değildir.</li>
<li><strong>Yalnızca gönderi öne çıkarma:</strong> Aylık yönetim ücreti ödüyorsanız işin ne kadarının Reklam Yöneticisi'nde yapıldığını sorun. Aradaki farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] bulabilirsiniz.</li>
</ul>
<h2>Ajansla mı çalışmalı, reklamı kendiniz mi yönetmelisiniz?</h2>
<p>Reklama her hafta düzenli zaman ayıramıyorsanız, ölçüm kurulumu gözünüzü korkutuyorsa ya da birden fazla kampanyayı birlikte yürütmeniz gerekiyorsa ajans mantıklıdır. Bütçeniz küçükse, tek bir hizmeti tanıtıyorsanız ve öğrenmeye vaktiniz varsa yönetim ücretini öğrenmeye ayırmak daha doğru olabilir. [[training|Canlı Meta reklam eğitimimizde]] 10 kişilik sınıfta kendi reklam hesabınız üzerinde çalışıyorsunuz; temel bilgiye sahip olmak, ileride bir ajansla çalışırken raporu okumanızı da kolaylaştırır.</p>
<h2>Karar vermeden önce ne yapmalısınız?</h2>
<p>İki ya da üç ajansa aynı dokuz soruyu sorun, cevapları yan yana yazın ve teklifin kapsamını yazılı isteyin. Bize de sorabilirsiniz: [[services|Meta reklam yönetimi hizmetimizin]] kapsamı açık, ilk ön görüşme ücretsiz. Görüşmede hesabınızı inceleyip ajansa mı eğitime mi ihtiyacınız olduğunu birlikte konuşuruz.</p>
""",
    "faq": [
      ("Reklam ajansına Facebook şifremi vermeli miyim?", "Hayır. Ajansı Meta işletme portföyünüze iş ortağı olarak ekleyip yalnızca gereken varlıkları paylaşabilirsiniz. Böylece şifreniz sizde kalır ve erişimi istediğinizde kaldırabilirsiniz."),
      ("Reklam hesabı ajansın mı, benim mi olmalı?", "Sizin olmalı. Ajansın reklamlarınızı yönetmesi için hesabın sahibi olması gerekmez; iş ortağı erişimi yeterlidir. Böylece ajans değişse bile geçmiş veriler, kitleler ve piksel sizde kalır."),
      ("Meta reklam ajansı ücreti nasıl belirlenir?", "Ajanslar genellikle sabit aylık ücret, reklam bütçesinin yüzdesi ya da ikisinin birleşimiyle çalışır. Karşılaştırırken yönetim ücretini, reklam bütçesini, Meta'nın konum ücretini ve kreatif maliyetini ayrı satırlarda isteyin."),
      ("Ajans satış garantisi verebilir mi?", "Kesin satış garantisi gerçekçi değildir; sonuç teklifinize, fiyatınıza, rekabete ve taleplere dönüş hızınıza da bağlıdır. Ajans size sonucu değil, yapılacak işi, ölçüm yöntemini ve raporlamayı taahhüt edebilir."),
    ],
  },
  "en": {
    "slug": "how-to-choose-a-facebook-ads-agency",
    "title": "How to choose a Facebook ads agency: 9 questions to ask",
    "desc": "How to choose a Facebook ads agency: 9 questions on account ownership, access, tracking, reports and fees, plus what retargeting services should include.",
    "answer": "To choose a Facebook ads agency, start with three questions: who owns the ad account and pixel, which result will be measured and how, and whether the fee is shown separately from ad spend. A good agency works through partner access instead of your password, reports spend and cost per result openly, and never guarantees sales.",
    "body": """
<p>Most Facebook ads agencies sound the same on a sales call: expert team, data-driven, great results. Full disclosure: we're a Meta ads agency too, so we aren't neutral here. Instead of telling you to pick us, we've listed the questions you can put to any agency, ours included, and what a good answer sounds like.</p>
<h2>What does a Facebook ads agency actually do?</h2>
<p>A Facebook ads agency (or Meta ads agency, since the same campaigns run on Instagram) sets the campaign objective and audience, directs copy and creative, sets up the pixel and conversion tracking, launches and adjusts campaigns, and reports on results. Check which of these each quote includes. Some cover only launching ads, with creative, tracking or landing pages billed on top.</p>
<h2>Which 9 questions should you ask before hiring one?</h2>
<ol>
<li><strong>Who will own the ad account?</strong> You should. The ad account, pixel and audiences belong in your business portfolio, with the agency given access.</li>
<li><strong>How will you access my account?</strong> Being asked for your password is a red flag. Meta has partner access for this, covered below.</li>
<li><strong>Which result are we working toward?</strong> Not “more visibility” but something you can count: messages, leads, bookings or sales.</li>
<li><strong>How will you measure it?</strong> If you sell online, expect to hear about the pixel and the [[post:donusum-api|Meta Conversions API]].</li>
<li><strong>What will I see in the report?</strong> At minimum spend, number of results and cost per result. Impressions and likes alone don't tell you whether the ads work.</li>
<li><strong>Is your fee separate from ad spend?</strong> They should be separate lines, and you should be able to see what goes to Meta in your own account.</li>
<li><strong>Who makes the ads?</strong> Agree on what you need to supply and whether you approve ads before they go live.</li>
<li><strong>Who will run my account day to day?</strong> It may not be the person on the sales call. Ask who answers your questions and how quickly.</li>
<li><strong>What happens if we part ways?</strong> Get the contract length, notice terms and what you keep in writing.</li>
</ol>
<h2>How do you give an agency access to your Facebook ad account?</h2>
<p>Meta's developer documentation separates two relationships: a business either owns an asset or accesses it as an agency, meaning a business that can manage assets owned by another business (<a href="https://developers.facebook.com/docs/business-management-apis/business-asset-management/" target="_blank" rel="noopener">Meta for Developers</a>). So an agency doesn't need to own your account to run your ads.</p>
<p>In practice you add the agency to your business portfolio as a partner and share only what it needs: the ad account, Page, pixel and, for a store, the catalog (<a href="https://www.facebook.com/business/help/1717412048538897" target="_blank" rel="noopener">Meta Business Help Center</a>). Access is granted by task, so advertising and analyzing can be assigned separately. The same documentation says a business with agency access only can't pass that asset on to others, and that agency access can be removed (<a href="https://developers.facebook.com/docs/business-management-apis/business-asset-management/guides/business-to-business" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>If the account is opened inside the agency's portfolio instead, you depend on them for your history, audiences and pixel once the relationship ends. Settle this on day one.</p>
<h2>What should Facebook retargeting services include?</h2>
<p>Some agencies sell retargeting as a separate service. Whether it's separate or part of full management, ask for these four things:</p>
<ul>
<li><strong>Working events:</strong> product views, add-to-carts and purchases reaching Meta correctly. Without them the audiences won't build.</li>
<li><strong>Audiences in your account:</strong> website visitors, people who engaged with your profile, and past customers, with clear time windows.</li>
<li><strong>Exclusions:</strong> recent buyers shouldn't keep seeing an ad for what they just bought.</li>
<li><strong>Different creative:</strong> a second ad needs a new reason to act, not a repeat of the first.</li>
</ul>
<p>If your site gets little traffic, be wary of a retargeting-only package: the audience may be too small to deliver. Our guide to [[post:yeniden-hedefleme|setting up Facebook retargeting ads]] shows the setup step by step, so you can judge what you're being quoted for.</p>
<h2>Which costs should the quote show?</h2>
<table>
<thead><tr><th>Cost</th><th>Paid to</th><th>What to ask</th></tr></thead>
<tbody>
<tr><td>Ad spend</td><td>Meta</td><td>Can I see it in my own account?</td></tr>
<tr><td>Location fee</td><td>Meta</td><td>Is it inside the quoted budget or added on top?</td></tr>
<tr><td>Management fee</td><td>Agency</td><td>Flat or a percentage of spend? What does it cover?</td></tr>
<tr><td>Setup and creative</td><td>Agency</td><td>One-off or monthly? How many images or videos?</td></tr>
</tbody>
</table>
<p>Location fees are new in 2026: Meta adds a charge, separate from the campaign budget, for ads shown to people in certain countries (<a href="https://www.facebook.com/business/help/1238737454289085" target="_blank" rel="noopener">Meta Business Help Center: location fees</a>). If you advertise in Türkiye, Meta has reportedly emailed advertisers to say the rate there drops from 5% to 2.5% on January 1, 2027 (<a href="https://n24.com.tr/sektorel/meta-turkiyede-reklam-konum-ucretini-yariya-indiriyor" target="_blank" rel="noopener">N24, in Turkish</a>). For the spend itself, see [[post:reklam-butcesi|how much to spend on Meta ads]].</p>
<h2>Does the agency need a Meta Business Partner badge?</h2>
<p>Meta gives a Business Partner badge to companies that qualify, with criteria that vary by solution type (<a href="https://www.facebook.com/business/marketing-partners" target="_blank" rel="noopener">Meta for Business</a>). It's a good sign, but it doesn't prove fit for your industry, and not having one doesn't make an agency weak. The answers to the nine questions tell you more.</p>
<h2>What are the red flags?</h2>
<ul>
<li><strong>Guaranteed sales or returns:</strong> results also depend on your offer, price, competition and how fast you reply.</li>
<li><strong>Advice before looking at your account:</strong> “double the budget” without seeing your campaigns is a guess.</li>
<li><strong>Screenshots without context:</strong> a result means little without the period, budget and industry.</li>
<li><strong>A monthly fee for boosted posts:</strong> ask how much of the work happens in Ads Manager. Here's [[post:one-cikar|how Boost and Ads Manager differ]].</li>
</ul>
<h2>Should you hire an agency or run the ads yourself?</h2>
<p>An agency makes sense if you can't give ads regular time each week, if tracking setup is holding you back, or if you need several campaigns running together. If your budget is small, you promote one service and you have time to learn, that fee may be better spent on learning. In our [[training|live Meta ads training]] you work on your own ad account in a class of 10, and knowing the basics also helps you read an agency's report later.</p>
<h2>What should you do before you decide?</h2>
<p>Put the same nine questions to two or three agencies, compare the answers side by side and get the scope in writing. You're welcome to ask us too: see what our [[services|Meta ads management service]] covers. The first consultation is free, and we'll talk through whether you need an agency or training.</p>
""",
    "faq": [
      ("Should I give a Facebook ads agency my password?", "No. Add the agency to your Meta business portfolio as a partner and share only the assets it needs. Your password stays with you and you can remove access later."),
      ("Who should own the Facebook ad account, me or the agency?", "You. An agency only needs partner access to run your ads. If you own the account, your history, audiences and pixel stay with you when you change agencies."),
      ("How do Facebook ads agencies charge?", "Usually a flat monthly fee, a percentage of ad spend, or a mix of both. Ask for the management fee, ad spend, Meta's location fee and creative costs as separate lines."),
      ("Do I need a separate Facebook retargeting agency?", "Usually not. Retargeting relies on the same pixel, audiences and ad account as your other campaigns, so it tends to work best when one team manages both."),
      ("Can an agency guarantee sales from Facebook ads?", "Not realistically. Results also depend on your offer, price, competition and reply speed. An agency can commit to the work, the tracking and the reporting."),
    ],
  },
},
{
  "key": "reklam-butcesi",
  "date": "2026-12-11",
  "updated": "2026-12-26",
  "minutes": 7,
  "cat": ("Başlangıç", "Basics"),
  "related": ["ajans-secimi", "gosterilmiyor", "one-cikar"],
  "tr": {
    "slug": "meta-reklam-butcesi-ne-kadar-olmali",
    "title": "Meta reklam bütçesi ne kadar olmalı? Minimum günlük bütçe",
    "desc": "Meta reklam bütçesi ne kadar olmalı, minimum günlük bütçe neye göre değişir? Günlük ve toplam bütçe farkı, sonuç değerinden bütçe hesabı ve artırma zamanı.",
    "answer": "Meta reklamları için herkese uyan tek bir bütçe rakamı yoktur; doğru bütçe, bir mesajın, formun ya da satışın size ne kadar değerli olduğundan geriye doğru hesaplanır. Önce ödeyebileceğiniz en yüksek sonuç maliyetini belirleyin, ardından reklam setinin birkaç gün içinde anlamlı sayıda sonuç üretebileceği bir test bütçesiyle başlayın ve bütçeyi sonuç maliyeti oturduktan sonra kademeli artırın.",
    "body": """
<p>Bize gelen işletme sahiplerinin ilk sorusu neredeyse her zaman aynı: “Meta reklamına ne kadar bütçe ayırmalıyım?” Dürüst cevap, herkese uyan tek bir rakam olmadığıdır. Maliyet; sektöre, bölgeye, rekabete, seçtiğiniz kampanya hedefine ve reklamın kalitesine göre değişir. Ama bütçeyi tahminle değil, hesapla belirlemek mümkün. Bu yazıda günlük ve toplam bütçe farkını, bütçeyi bir sonucun değerinden nasıl hesapladığımızı, öğrenme aşamasının bütçeyle ilişkisini ve bütçeyi ne zaman artırmanız gerektiğini anlatıyoruz.</p>
<h2>Günlük bütçe mi, toplam bütçe mi?</h2>
<p>Meta'da bütçeyi iki şekilde verebilirsiniz. Meta'nın geliştirici dokümanına göre günlük bütçe, bir reklam seti ya da kampanya için her gün harcamaya razı olduğunuz <strong>ortalama</strong> tutardır; toplam (ömür boyu) bütçe ise reklamın tüm yayın süresi boyunca harcamaya razı olduğunuz tutardır ve bu tutarın üzerinde ücretlendirilmezsiniz (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md" target="_blank" rel="noopener">Meta for Developers</a>). “Ortalama” kelimesi önemli: fırsatın daha iyi olduğu günlerde Meta günlük bütçenin üzerinde harcayabilir, daha zayıf günlerde altında kalabilir.</p>
<table>
<thead><tr><th>Bütçe türü</th><th>Nasıl çalışır?</th><th>Ne zaman uygun?</th></tr></thead>
<tbody>
<tr><td>Günlük bütçe</td><td>Harcama her güne ortalama olarak yayılır</td><td>Sürekli açık kalan mesaj, form ya da satış kampanyaları</td></tr>
<tr><td>Toplam bütçe</td><td>Harcama reklamın tüm süresine yayılır, toplam tutar aşılmaz</td><td>Kayıt dönemi, açılış, indirim haftası gibi başı ve sonu belli kampanyalar</td></tr>
</tbody>
</table>
<h2>Meta reklamlarında minimum günlük bütçe ne kadar?</h2>
<p>Kısa cevap: Meta'da herkes için geçerli tek bir minimum günlük bütçe rakamı yoktur. Minimum tutar, reklam hesabınızın para birimine ve reklam setinin neye göre optimize edildiğine göre değişir. Meta'nın geliştirici dokümanı, açık artırma kampanyalarında bir reklam seti için minimum günlük bütçeyi dört ayrı değer olarak tanımlar (<a href="https://developers.facebook.com/docs/marketing-api/reference/minimum-budget" target="_blank" rel="noopener">Meta for Developers</a>):</p>
<table>
<thead><tr><th>Reklam seti neye göre optimize ediliyor?</th><th>Meta'nın verdiği örnekler</th></tr></thead>
<tbody>
<tr><td>Gösterim</td><td>Reklamın olabildiğince çok kez gösterilmesi</td></tr>
<tr><td>Video görüntüleme</td><td>Videonun izlenmesi</td></tr>
<tr><td>Sık gerçekleşen eylemler</td><td>Tıklama, beğeni</td></tr>
<tr><td>Seyrek gerçekleşen eylemler</td><td>Mobil uygulama yükleme, teklif alma</td></tr>
</tbody>
</table>
<p>Aynı dokümana göre bu değerler hesabın para birimine göre verilir ve manuel teklif kullanıyorsanız teklif tutarınıza göre de değişebilir. Dokümanda sabit bir tutar yer almaz; geçerli minimum hesabınıza göre belirlenir ve reklam setine bunun altında bir günlük bütçe veremezsiniz. Yani “Meta'da günde en az kaç TL harcanır?” sorusunun cevabı hesaptan hesaba ve hedeften hedefe değişir.</p>
<p>Asıl dikkat etmeniz gereken nokta şu: Meta'nın kabul ettiği minimum, reklamın iyi çalışacağı bütçe anlamına gelmez. Minimum bütçeyle açılan bir reklam seti genellikle öğrenme aşamasından çıkmaya yetecek sonucu toplayamaz ve “Bütçe çok düşük” uyarısıyla karşılaşabilirsiniz (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Bu yüzden günlük bütçeyi Meta'nın minimumundan değil, aşağıdaki hesaptan başlatmanızı öneriyoruz.</p>
<h2>Meta reklam bütçesi nasıl hesaplanır?</h2>
<p>Biz bütçeyi “ne kadar harcayabilirim?” sorusuyla değil, “bir sonuç için en fazla ne ödeyebilirim?” sorusuyla başlatıyoruz. Adımlar şöyle:</p>
<ol>
<li><strong>Tek bir sonuç seçin.</strong> Reklamdan ne bekliyorsunuz: WhatsApp mesajı, form, randevu ya da satış? Kampanya hedefini buna göre seçin; yanlış hedef, bütçe ne olursa olsun yanlış sonuç getirir.</li>
<li><strong>Bir müşterinin size değerini bulun.</strong> Bir müşteriden ortalama ne kadar kâr ediyorsunuz? Anaokulu için bir kayıt, e-ticaret için bir sipariş, güzellik salonu için tekrar eden bir müşteri farklı değerlerdir.</li>
<li><strong>Dönüşüm oranınızı tahmin edin.</strong> Gelen mesaj ya da formların kaçta kaçı müşteriye dönüşüyor? Kendi geçmiş verinizi kullanın.</li>
<li><strong>En yüksek sonuç maliyetini hesaplayın.</strong> Örnek bir hesap: bir müşteriden kârınız 3.000 TL ise ve 10 mesajdan 1'i müşteriye dönüşüyorsa, mesaj başına 300 TL'nin üzerinde ödemek zarar demektir. Bu rakamlar yalnızca hesap yöntemini göstermek içindir; kendi işletmenizin sayılarını koyun.</li>
<li><strong>Test bütçesini belirleyin.</strong> Reklam setinin birkaç gün içinde karar vermenize yetecek sayıda sonuç üretebileceği bir bütçe seçin. Yalnızca bir iki sonuç getiren bir bütçe, reklamın iyi mi kötü mü olduğunu söylemez.</li>
<li><strong>Karar için yeterli süre tanıyın.</strong> İlk günlerde sonuçlar dalgalanır. Örneğin WhatsApp Business'ın kurulum rehberi, en iyi sonuç için reklamın en az yedi gün yayında kalmasını öneriyor (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>).</li>
</ol>
<h2>Öğrenme aşaması bütçeyi nasıl etkiler?</h2>
<p>Yeni açılan ya da önemli ölçüde değiştirilen bir reklam seti önce öğrenme aşamasından geçer; Meta bu sürede reklamı kime göstereceğini öğrenir. Meta'nın dokümanında reklam setinin öğrenme durumu üç şekilde raporlanır: hâlâ öğreniyor, öğrenme aşamasından çıktı ya da öğrenme aşamasından çıkmaya yetecek sonuç üretemiyor. Aynı dokümana göre önemli düzenlemeler reklam setini yeniden öğrenme aşamasına sokar (<a href="https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-learning-stage-info" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Bunun bütçeye iki pratik sonucu var. Birincisi, küçük bir bütçeyi çok sayıda reklam setine bölerseniz hiçbiri yeterli sonuç toplayamaz; Reklam Yöneticisi'nde “Öğrenme sınırlı” ya da “Bütçe çok düşük” uyarıları bu yüzden çıkar (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). İkincisi, bütçeyi ya da kitleyi her gün değiştirmek reklam setini sürekli başa döndürebilir. Reklamınız hiç gösterim almıyorsa bütçe dışındaki sebepleri de [[post:gosterilmiyor|reklamınız canlı ama gösterilmiyorsa bakılacak 7 sebep]] yazımızda anlattık.</p>
<h2>Bütçe kampanyada mı, reklam setinde mi verilmeli?</h2>
<p>Bütçeyi her reklam setine ayrı ayrı verebilir ya da kampanya düzeyinde tek bir bütçe belirleyebilirsiniz. Meta, kampanya düzeyindeki bu seçeneğe Advantage kampanya bütçesi diyor: Meta reklam setleriniz arasında sonuç için en iyi fırsatları sürekli arar ve kampanya bütçesini bu sonuçları almak için gerçek zamanlı olarak dağıtır (<a href="https://developers.facebook.com/docs/marketing-api/bidding/guides/advantage-campaign-budget" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Bizim pratiğimizde, birbirine benzer kitleleri ya da görselleri karşılaştırırken kampanya bütçesi işi kolaylaştırır. Her reklam setine eşit para harcatmanız gereken durumlarda, örneğin iki farklı şubeyi ayrı ayrı tanıtırken, reklam seti bütçesi daha kontrollüdür.</p>
<h2>Bütçeyi ne zaman artırmalısınız?</h2>
<ul>
<li><strong>Sonuç maliyeti hedefin altındaysa ve birkaç gündür istikrarlıysa.</strong> Tek bir iyi güne bakarak bütçeyi katlamayın.</li>
<li><strong>Artışı kademeli yapın.</strong> Büyük ve ani değişiklikler reklam setini yeniden öğrenme aşamasına sokabilir; artırdıktan sonra sonucu birkaç gün izleyin.</li>
<li><strong>Ölçüm doğruysa.</strong> Satış ya da form ölçümü eksikse hangi reklamın para kazandırdığını göremezsiniz; bütçeyi artırmak tahmine para harcamak olur. Satış kampanyalarında bu kararı [[post:roas|ROAS ve başa baş ROAS hesabına]] göre vermenizi öneriyoruz.</li>
<li><strong>Gelen talebi karşılayabiliyorsanız.</strong> Mesajlara geç dönülüyorsa daha fazla bütçe daha fazla kaçan müşteri demektir.</li>
</ul>
<h2>Bütçe konusunda en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Bütçeyi “Öne Çıkar” butonuyla birkaç gönderiye dağıtıp sonucu ölçmemek. Farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</li>
<li>Küçük bütçeyi çok sayıda reklam setine bölmek.</li>
<li>İlk iki günün sonucuna bakıp reklamı kapatmak ya da bütçeyi değiştirmek.</li>
<li>Sorunu bütçede aramak; oysa reklam gösterim alıp mesaj getirmiyorsa sebep çoğu zaman kurgudadır. Bu durumu [[post:mesaj-gelmiyor|gösterim alıp mesaj getirmeyen reklamlar]] yazımızda ele aldık.</li>
</ul>
<h2>Bütçenizi birlikte planlayalım mı?</h2>
<p>Sektörünüze ve hedefinize göre test bütçesini, kampanya yapısını ve ölçümü sizin için kurmamızı isterseniz [[services|Meta reklam yönetimi hizmetimize]] göz atın. Yönetim ücreti ile reklam bütçesini ayırmak gibi konuları [[post:ajans-secimi|Meta reklam ajansı nasıl seçilir rehberimizde]] anlattık. Bütçe kararlarını kendi hesabınızda kendiniz vermeyi öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] bu hesabı eğitmenle birlikte adım adım yapıyoruz.</p>
""",
    "faq": [
      ("Meta reklamı için minimum günlük bütçe ne kadar?", "Herkes için geçerli tek bir rakam yoktur. Meta'nın dokümanına göre minimum günlük bütçe, hesabın para birimine ve reklam setinin gösterime, video görüntülemeye, tıklama gibi sık eylemlere ya da uygulama yükleme gibi seyrek eylemlere göre optimize edilmesine göre değişir. Reklam setine bu tutarın altında günlük bütçe verilemez."),
      ("Meta'nın kabul ettiği minimum bütçeyle reklam vermek yeterli mi?", "Çoğu zaman değil. Minimum tutar yalnızca reklamın yayına girebileceği alt sınırdır; reklam setinin öğrenme aşamasından çıkacak kadar sonuç toplaması için genellikle daha yüksek bir bütçe gerekir. Bütçe yetersizse “Bütçe çok düşük” uyarısı görebilirsiniz."),
      ("Günlük bütçe mi, toplam bütçe mi seçmeliyim?", "Sürekli açık kalan kampanyalar için günlük bütçe, başı ve sonu belli kampanyalar için toplam bütçe genellikle daha uygundur. Günlük bütçe bir ortalamadır; bazı günler biraz daha fazla, bazı günler daha az harcanabilir."),
      ("Meta reklam bütçesi nasıl hesaplanır?", "Bir müşterinin size kazandırdığı kârı ve gelen mesaj ya da formların kaçta kaçının müşteriye dönüştüğünü kullanarak ödeyebileceğiniz en yüksek sonuç maliyetini hesaplayın. Test bütçesini, birkaç gün içinde karar verecek kadar sonuç getirecek şekilde belirleyin."),
      ("Bütçeyi değiştirmek reklamı olumsuz etkiler mi?", "Önemli düzenlemeler reklam setini yeniden öğrenme aşamasına sokabilir. Bu yüzden bütçeyi her gün değiştirmek yerine, sonuç maliyeti istikrarlı olduğunda kademeli artırmanızı öneriyoruz."),
    ],
  },
  "en": {
    "slug": "how-much-to-spend-on-meta-ads",
    "title": "Meta ads cost per day and minimum daily budget explained",
    "desc": "How much do Meta ads cost per day, and what is the minimum daily budget? Work out your budget from what a lead or sale is worth, and know when to scale.",
    "answer": "There's no single right budget for Meta ads; the right number is worked out backwards from what a message, lead or sale is worth to you. Set the highest cost per result you can afford, start with a test budget that lets the ad set produce enough results within a few days, and scale gradually once your cost per result settles.",
    "body": """
<p>The first question most business owners ask us is: “How much should I spend on Facebook and Instagram ads?” The honest answer is that no single number fits everyone. Costs depend on your industry, location, competition, campaign objective and creative. But you can set a budget by calculation rather than by gut feeling. Below we cover daily vs lifetime budgets, how we work out a budget from the value of a result, how the learning phase ties in, and when to scale.</p>
<h2>Daily budget or lifetime budget?</h2>
<p>Meta gives you two ways to set a budget. According to Meta's developer documentation, a daily budget is the <strong>average</strong> amount you're willing to spend on an ad set or campaign each day, while a lifetime budget is what you're willing to spend over the entire run, and you won't be charged more than it (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/bidding/overview/budgets.md" target="_blank" rel="noopener">Meta for Developers</a>). “Average” matters: on days with better opportunities Meta may spend above your daily budget, and less on weaker days.</p>
<table>
<thead><tr><th>Budget type</th><th>How it works</th><th>Best for</th></tr></thead>
<tbody>
<tr><td>Daily budget</td><td>Spend is paced as an average per day</td><td>Always-on message, lead or sales campaigns</td></tr>
<tr><td>Lifetime budget</td><td>Spend is paced over the whole run; the total is never exceeded</td><td>Campaigns with a fixed start and end, such as enrollment periods, openings or sale weeks</td></tr>
</tbody>
</table>
<h2>What is the minimum daily budget for Meta ads?</h2>
<p>Short answer: there's no single minimum daily budget that applies to everyone. The minimum depends on your ad account's currency and on what the ad set is optimized for. Meta's developer documentation defines the minimum daily budget for an ad set in an auction campaign as four separate values (<a href="https://developers.facebook.com/docs/marketing-api/reference/minimum-budget" target="_blank" rel="noopener">Meta for Developers</a>):</p>
<table>
<thead><tr><th>What the ad set is optimized for</th><th>Meta's examples</th></tr></thead>
<tbody>
<tr><td>Impressions</td><td>Showing the ad as many times as possible</td></tr>
<tr><td>Video views</td><td>People watching the video</td></tr>
<tr><td>High-frequency actions</td><td>Clicks, likes</td></tr>
<tr><td>Low-frequency actions</td><td>Mobile app installs, offer claims</td></tr>
</tbody>
</table>
<p>The same documentation says these values are given in your account's currency and can also depend on your bid amount if you use a manual bid. The documentation lists no fixed amount; the minimum is set per account, and you can't give an ad set a daily budget below it. So “what's the least I can spend per day on Meta?” has a different answer for each account and objective.</p>
<p>What matters more is that the minimum Meta accepts is not the budget your ad needs to work. An ad set running at the minimum usually can't gather enough results to exit the learning phase, and you may see a “Budget too low” warning (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta Business Help Center</a>). So we recommend setting your daily budget from the calculation below, not from Meta's floor.</p>
<h2>How do you work out a Meta ads budget?</h2>
<p>We don't start with “how much can I spend?” but with “what's the most I can pay for one result?” Here's the process:</p>
<ol>
<li><strong>Pick one result.</strong> What do you want from the ad: a WhatsApp message, a lead form, a booking or a sale? Choose the campaign objective to match; the wrong objective brings the wrong result at any budget.</li>
<li><strong>Know what a customer is worth.</strong> What's your average profit per customer? A preschool enrollment, an online order and a repeat salon client are worth very different amounts.</li>
<li><strong>Estimate your conversion rate.</strong> What share of messages or leads become customers? Use your own past numbers.</li>
<li><strong>Calculate your maximum cost per result.</strong> A worked example: if a customer brings you 3,000 TL in profit and 1 in 10 messages becomes a customer, paying more than 300 TL per message loses money. These figures only illustrate the method; plug in your own.</li>
<li><strong>Set a test budget.</strong> Choose a budget that lets the ad set produce enough results within a few days to make a decision. A budget that brings one or two results tells you nothing about whether the ad works.</li>
<li><strong>Give it enough time.</strong> Results swing in the first days. WhatsApp Business's setup guide, for example, recommends running ads for at least seven days for best results (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>).</li>
</ol>
<h2>How does the learning phase affect your budget?</h2>
<p>A new or significantly edited ad set first goes through a learning phase while Meta works out who to show it to. Meta's documentation reports learning status in three ways: still learning, exited the learning phase, or not generating enough results to exit it. The same documentation notes that significant edits send an ad set back into learning (<a href="https://developers.facebook.com/docs/marketing-api/reference/ad-campaign-learning-stage-info" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>That has two practical consequences. First, if you split a small budget across many ad sets, none of them gathers enough results, which is why Ads Manager shows “Learning limited” or “Budget too low” warnings (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta Business Help Center</a>). Second, changing the budget or audience every day can keep resetting the ad set. If your ad gets no impressions at all, we cover the non-budget causes in [[post:gosterilmiyor|7 reasons an active Meta ad isn't delivering]].</p>
<h2>Should you set the budget at campaign or ad set level?</h2>
<p>You can give each ad set its own budget or set a single budget at campaign level. Meta calls the campaign-level option Advantage campaign budget: Meta continuously looks for the best opportunities for results across your ad sets and distributes the campaign budget in real time to get them (<a href="https://developers.facebook.com/docs/marketing-api/bidding/guides/advantage-campaign-budget" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>In our practice, a campaign budget makes life easier when you're comparing similar audiences or creatives. When each ad set must get a fixed share, for example promoting two separate branches, ad set budgets give you more control.</p>
<h2>When should you increase your budget?</h2>
<ul>
<li><strong>When cost per result is below target and steady for several days.</strong> Don't double the budget on the strength of one good day.</li>
<li><strong>Gradually.</strong> Large, sudden changes can push the ad set back into learning; watch results for a few days after each increase.</li>
<li><strong>When tracking is reliable.</strong> Without proper sales or lead tracking you can't see which ad makes money, so scaling is guesswork. For sales campaigns, we base this call on [[post:roas|ROAS and your break-even ROAS]].</li>
<li><strong>When you can handle the demand.</strong> If replies are already slow, more budget just means more lost customers.</li>
</ul>
<h2>What are the most common budget mistakes?</h2>
<ul>
<li>Spreading the budget across a few boosted posts and never measuring results. We explain the difference in our [[post:one-cikar|Boost vs Ads Manager comparison]].</li>
<li>Splitting a small budget across too many ad sets.</li>
<li>Switching off the ad or changing the budget after two days of data.</li>
<li>Blaming the budget when the setup is the problem: if the ad gets impressions but no messages, see [[post:mesaj-gelmiyor|why your Meta ad gets impressions but no messages]].</li>
</ul>
<h2>Want help planning your budget?</h2>
<p>If you'd like us to set up the test budget, campaign structure and tracking for your industry and goal, take a look at our [[services|Meta ad management services]]. To compare agency fees and scope, read [[post:ajans-secimi|how to choose a Facebook ads agency]]. If you'd rather learn to make these budget calls yourself, we work through them with you on your own account in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("What is the minimum daily budget for Meta ads?", "There's no single figure for everyone. According to Meta's documentation, the minimum daily budget depends on your account currency and on whether the ad set is optimized for impressions, video views, high-frequency actions like clicks, or low-frequency actions like app installs. You can't set an ad set's daily budget below it."),
      ("Is Meta's minimum daily budget enough to get results?", "Usually not. The minimum is just the floor for the ad to run; an ad set typically needs a higher budget to gather enough results to exit the learning phase. If it doesn't, you may see a “Budget too low” warning."),
      ("Should I use a daily or lifetime budget?", "A daily budget usually suits always-on campaigns, and a lifetime budget suits campaigns with a fixed start and end. A daily budget is an average, so some days spend a little more and some a little less."),
      ("How do I calculate a Facebook ads budget?", "Use your profit per customer and the share of messages or leads that become customers to work out the highest cost per result you can afford. Then set a test budget that brings enough results within a few days to make a decision."),
      ("Does changing the budget hurt performance?", "Significant edits can send an ad set back into the learning phase. So rather than changing the budget daily, we suggest increasing it gradually once cost per result is stable."),
    ],
  },
},
{
  "key": "whatsapp-reklami",
  "date": "2026-12-10",
  "updated": "2027-01-02",
  "minutes": 9,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["mesaj-gelmiyor", "form-reklami", "reklam-butcesi"],
  "tr": {
    "slug": "whatsapp-reklami-nasil-yapilir",
    "title": "WhatsApp reklamı nasıl yapılır? Meta'da adım adım kurulum",
    "desc": "WhatsApp reklamı nasıl verilir? Reklam Yöneticisi ve WhatsApp Business uygulamasından kurulum, hedef seçimi, Durum yerleşimi, karşılama mesajı ve sık hatalar.",
    "answer": "WhatsApp reklamı, Facebook ya da İnstagram'da gösterilen ve tıklayan kişinin işletmenizle WhatsApp sohbetini açan bir Meta reklamıdır. WhatsApp reklamı vermek için WhatsApp Business numaranızı Facebook sayfanıza bağlayın, Reklam Yöneticisi'nde kampanya açıp dönüşüm yeri olarak mesajlaşma uygulamalarından WhatsApp'ı seçin, ardından hazır karşılama mesajını ve sık sorulan soru butonlarını düzenleyin. Daha basit bir reklamı doğrudan WhatsApp Business uygulamasından da oluşturabilirsiniz.",
    "body": """
<p>Türkiye'de pek çok müşteri bir işletmeyle ilk konuşmasını WhatsApp'ta yapmayı tercih ediyor: form doldurmak ya da aramak yerine “fiyat nedir?” diye yazmak daha kolay geliyor. Bu yüzden anaokulu, güzellik salonu, emlak ofisi ve mağaza gibi yerel işletmelerde en sık kurduğumuz kampanya, tıklayınca doğrudan WhatsApp sohbeti açan reklamlar. Bu yazıda WhatsApp reklamının ne olduğunu, Reklam Yöneticisi'nde adım adım nasıl kurulduğunu, hangi kampanya hedefinin seçileceğini ve en sık yapılan hataları anlatıyoruz.</p>
<h2>WhatsApp reklamı nedir, nerede görünür?</h2>
<p>Meta'nın tanımıyla bu reklamlar, işletmenizle WhatsApp sohbeti açan bir Facebook ya da İnstagram reklamıdır (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>). Yani reklam WhatsApp'ın içinde değil, Facebook ve İnstagram akışında, hikâyelerde ve diğer Meta yerleşimlerinde gösterilir; kişi “WhatsApp'tan mesaj gönder” butonuna dokunduğunda telefonunda sizinle sohbet açılır. Meta'nın geliştirici dokümanına göre bu reklamlarda tek görsel, video, carousel (kaydırmalı) ya da slayt gösterisi kullanılabiliyor (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>WhatsApp'ın kendi içinde de reklam dönemi başladı: Meta, Haziran 2025'te WhatsApp'ın Güncellemeler sekmesinde Durum (Status) arasında reklam göstereceğini, bu reklamların kişisel sohbetlerden uzakta yalnızca bu sekmede yer alacağını ve özelliği aylar içinde kademeli olarak açacağını duyurdu (<a href="https://about.fb.com/news/2025/06/helping-you-find-more-channels-businesses-on-whatsapp/" target="_blank" rel="noopener">Meta</a>). Bu yazıdaki kurulum ise yaygın olarak kullanılan, Facebook ve İnstagram'dan WhatsApp'a yönlendiren reklamlar içindir.</p>
<h2>WhatsApp reklamı için hangi kampanya hedefi seçilmeli?</h2>
<p>Meta, WhatsApp'a yönlendiren reklamları Etkileşim, Potansiyel Müşteri, Satışlar ve Trafik hedefleriyle destekliyor (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>). Seçim, reklamdan ne beklediğinize göre değişir:</p>
<table>
<thead><tr><th>Amacınız</th><th>Kampanya hedefi</th><th>Ne beklemeli?</th></tr></thead>
<tbody>
<tr><td>Fiyat, randevu, stok sorusu almak</td><td>Etkileşim (mesaj)</td><td>Sohbet başlatma ihtimali yüksek kişilere gösterim; çoğu yerel işletme için ilk tercih</td></tr>
<tr><td>Sohbetten nitelikli aday toplamak</td><td>Potansiyel Müşteri</td><td>Sohbetler aday olarak optimize edilir; mesajları takip eden bir ekip gerekir</td></tr>
<tr><td>Sohbetin sonunda satış yapmak</td><td>Satışlar</td><td>Satış ölçümü kurulu olmalı; e-ticaret ve hazır ürün satan işletmelere uygun</td></tr>
</tbody>
</table>
<p>Biz yeni başlayan çoğu işletmede Etkileşim hedefiyle başlıyoruz. Bilinirlik hedefiyle açılan bir reklamın neden mesaj getirmediğini [[post:mesaj-gelmiyor|reklam gösterim alıyor ama mesaj gelmiyor]] yazımızda anlattık.</p>
<h2>WhatsApp reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>WhatsApp Business numaranızı sayfanıza bağlayın.</strong> Reklamı verdiğiniz Facebook sayfasında, mesajların geleceği WhatsApp Business numarasını bağlı hâle getirin. Ekipte birden fazla kişi mesajlara bakacaksa bu numaranın hangi telefonda açık olacağını baştan belirleyin.</li>
<li><strong>Kampanyayı açın.</strong> Reklam Yöneticisi'nde “Oluştur”a tıklayın, yukarıdaki tabloya göre hedefi seçin ve kampanyaya bir ad verin.</li>
<li><strong>Dönüşüm yeri olarak WhatsApp'ı seçin.</strong> Reklam seti düzeyinde dönüşüm bölümünde “Mesajlaşma uygulamaları”nı, ardından WhatsApp'ı işaretleyin (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>).</li>
<li><strong>Bütçe ve süreyi belirleyin.</strong> WhatsApp Business'ın kurulum rehberi, en iyi sonuç için reklamın en az yedi gün yayında kalmasını öneriyor (aynı kaynak). İlk günlerde sonuçlar dalgalanabilir; kararı birkaç günlük veriyle verin. Günlük tutarı belirlerken [[post:reklam-butcesi|Meta reklam bütçesi hesaplama rehberimizdeki]] adımları kullanabilirsiniz.</li>
<li><strong>Kitleyi hizmet verdiğiniz bölgeyle sınırlayın.</strong> Yerel bir işletmeyseniz konumu adresiniz çevresine daraltın; size hiç gelemeyecek kişilerden gelen mesajlar hem zaman alır hem bütçeyi harcar. WhatsApp Business'ın kurulum sayfası en iyi sonucun en az 2–10 milyon kişilik kitlelerle alındığını belirtiyor (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>); yerel bir işletmede bu büyüklüğe çoğu zaman ulaşılamaz. Bu yüzden konumu hizmet bölgenizle sınırlayıp kitleyi ilgi alanlarıyla ayrıca daraltmamanızı öneriyoruz.</li>
<li><strong>Reklamı ve karşılama mesajını hazırlayın.</strong> Görseli, metni ve “WhatsApp'tan mesaj gönder” butonunu ekleyin. Ardından kişinin sohbete dokunduğunda göreceği hazır mesajı düzenleyin: Meta'nın geliştirici dokümanında varsayılan metin “Hello! Can I get more info on this?” olarak geçiyor; bunu reklamınıza uygun Türkçe bir cümleyle değiştirin. İsterseniz kişinin tek dokunuşla seçebileceği sık sorulan soru butonları da ekleyebilirsiniz (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Yayınlayın ve mesajlara hazır olun.</strong> Reklam yayına girdiğinde fiyat, adres, uygun gün gibi sorular için hazır cevaplarınız ve otomatik karşılama mesajınız olsun.</li>
</ol>
<h2>WhatsApp reklamı nereden verilir: Reklam Yöneticisi mi, WhatsApp Business uygulaması mı?</h2>
<p>WhatsApp reklamı vermenin tek yolu Reklam Yöneticisi değil. WhatsApp'ın yardım sayfasına göre WhatsApp Business uygulamasının içinden de, tıklayınca sizinle WhatsApp sohbeti açan Facebook ve İnstagram reklamları oluşturabilirsiniz. Reklamı hazırlarken görseli, harcamayı, süreyi ve hedef kitleyi seçersiniz; ödemeyi Facebook reklam hesabınızdaki ödeme yöntemiyle yapabilirsiniz. Aynı sayfa önemli bir ayrıntıyı da belirtiyor: Facebook sayfanızı WhatsApp Business hesabınıza bağlamadıysanız reklamlarınız yalnızca Facebook'ta gösterilir; İnstagram'da da gösterilmesi için sayfanızı bağlamanız gerekir (<a href="https://faq.whatsapp.com/491963319630082" target="_blank" rel="noopener">WhatsApp Yardım Merkezi</a>).</p>
<table>
<thead><tr><th>Nereden?</th><th>Ne zaman uygun?</th><th>Dikkat edilecek nokta</th></tr></thead>
<tbody>
<tr><td>Reklam Yöneticisi</td><td>Kampanya hedefini, konumu, yerleşimleri, bütçeyi ve ölçümü tam kontrol etmek, birden fazla reklamı karşılaştırmak istiyorsanız</td><td>Kurulum daha fazla adım ister; yukarıdaki adımlar bu yol içindir</td></tr>
<tr><td>WhatsApp Business uygulaması</td><td>Telefondan hızlıca tek bir reklam açmak istiyorsanız</td><td>Seçimler görsel, harcama, süre ve kitleyle sınırlıdır; sayfa bağlı değilse reklam yalnızca Facebook'ta görünür</td></tr>
<tr><td>WhatsApp Durum (Status) yerleşimi</td><td>Reklamın WhatsApp'ın Güncellemeler sekmesinde de görünmesini istiyorsanız</td><td>Reklam Yöneticisi'nden, İnstagram Hikâyeler yerleşimiyle birlikte seçilir; tek başına Durum kampanyası açılamaz</td></tr>
</tbody>
</table>
<p>Durum yerleşimi için Meta'nın Kasım 2026'da güncellenen geliştirici dokümanı şu kuralları sayıyor: WhatsApp Durum, yalnızca İnstagram Hikâyeler de seçildiğinde kullanılabiliyor; tek görsel, tek video ve en fazla 10 kartlı carousel destekleniyor; hedeflerden biri olarak WhatsApp sohbeti dönüşüm yeri seçilebiliyor. Yerleşim AB, Birleşik Krallık ve birkaç ülke dışında tüm dünyada açık; konut, istihdam, finans ve siyaset gibi özel reklam kategorilerindeki kampanyalar ise bu yerleşime uygun değil (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-in-whatsapp-status" target="_blank" rel="noopener">Meta for Developers</a>). Emlak reklamı veriyorsanız bu yüzden Durum yerleşimini hesaba katmayın.</p>
<p>Biz ilk kampanyayı her zaman Reklam Yöneticisi'nden kurmayı öneriyoruz: hangi reklamın kaç sohbet getirdiğini ve sohbet başına maliyeti yalnızca orada net biçimde karşılaştırabilirsiniz. WhatsApp Business uygulamasından açılan reklam, zaman kısıtlı olduğunuz günlerde pratik bir yedektir.</p>
<h2>Karşılama mesajı ve hazır sorular nasıl yazılmalı?</h2>
<p>Kişi reklama dokunduğunda sohbet kutusunda gördüğü ilk cümle, yazıp yazmayacağını belirler. Biz şu üç kuralı uyguluyoruz:</p>
<ul>
<li><strong>Reklamla aynı konuyu söyleyin.</strong> Reklamda “Ocak dönemi kayıtları” yazıyorsa hazır mesaj da “Ocak dönemi kayıtları hakkında bilgi almak istiyorum” olsun. Böylece hangi reklamdan geldiğini de anlarsınız.</li>
<li><strong>Kısa tutun.</strong> Gönder tuşuna basmak tek dokunuş olmalı; kişiden ad, bütçe gibi bilgileri ilk mesajda istemeyin.</li>
<li><strong>Soru butonlarını gerçek sorulardan seçin.</strong> “Fiyatlar nedir?”, “Hafta sonu açık mısınız?”, “Adresiniz nerede?” gibi, size en sık sorulan soruları buton yapın.</li>
</ul>
<h2>WhatsApp reklamı mı, form reklamı mı?</h2>
<p>WhatsApp reklamı, gün içinde mesajlara hızlı dönebilen işletmeler için uygundur: müşteri sorusunu hemen sorar, siz de anında cevap verirsiniz. Ekibiniz mesaj takibi yerine kişileri telefonla arayarak satış yapıyorsa form reklamı daha uygun olabilir. İki yöntemi ayrıntılı karşılaştırdığımız [[post:form-reklami|Meta form reklamı nasıl yapılır]] yazımıza bakabilirsiniz. Randevu sorusunun yoğun olduğu bir sektör örneği için de [[post:guzellik|güzellik salonu reklamı rehberimizi]] okuyabilirsiniz.</p>
<h2>WhatsApp Business API kullanıyorsanız neye dikkat etmelisiniz?</h2>
<p>Mesajlarınızı ücretsiz WhatsApp Business uygulaması yerine bir yazılım üzerinden WhatsApp Business Platformu (API) ile yönetiyorsanız, mesaj ücretleri de hesaba girer. Meta'nın fiyatlandırma sayfasına göre platformda 1 Temmuz 2025'ten beri mesaj başına ücretlendirme uygulanıyor. Kişi size Android ya da iOS uygulamasından WhatsApp'a yönlendiren bir reklam üzerinden yazdığında ve siz 24 saat içinde cevap verdiğinizde, 72 saat açık kalan ücretsiz bir pencere başlıyor ve bu süre içinde gönderdiğiniz tüm mesajlar ücretsiz oluyor (<a href="https://developers.facebook.com/docs/whatsapp/pricing" target="_blank" rel="noopener">Meta for Developers</a>). Bu da reklamdan gelen kişiye ilk gün hızlı dönmeniz için bir neden daha.</p>
<h2>WhatsApp reklamında en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Bilinirlik hedefiyle WhatsApp butonu eklemek ve mesaj beklemek.</li>
<li>Hazır mesajı varsayılan genel metinle bırakmak.</li>
<li>Konumu tüm Türkiye'ye açık bırakıp hizmet veremeyeceğiniz yerlerden mesaj toplamak.</li>
<li>Mesajlara saatler sonra, hatta ertesi gün dönmek.</li>
<li>Reklamda ne sunduğunuzu açıkça yazmamak; kişinin neden yazacağını bilmemesi.</li>
</ul>
<p>Reklamınız yayında görünüp hiç gösterim almıyorsa sorun kurulumdan önce teslimattadır; o durum için [[post:gosterilmiyor|reklamınız canlı ama gösterilmiyorsa bakılacak sebepleri]] anlattık.</p>
<h2>WhatsApp reklamlarınızı birlikte kuralım mı?</h2>
<p>Kampanya hedefini, konum kurgusunu, karşılama mesajını ve mesaj takibini sizin için kurmamızı isterseniz [[services|Meta reklam yönetimi hizmetimize]] göz atın. WhatsApp reklamını kendi hesabınızda kendiniz kurmayı öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] bu kurulumu eğitmenle birlikte adım adım yapıyoruz.</p>
""",
    "faq": [
      ("WhatsApp reklamı nereden verilir?", "WhatsApp'a yönlendiren reklamlar Meta Reklam Yöneticisi'nden ya da WhatsApp Business uygulamasının içinden verilir. Reklam Facebook ve İnstagram'da gösterilir, tıklayan kişi işletmenizle WhatsApp sohbetini açar. İnstagram'da da gösterilmesi için Facebook sayfanızın WhatsApp Business hesabınıza bağlı olması gerekir."),
      ("WhatsApp Business uygulamasından reklam verilebilir mi?", "Evet. WhatsApp Business uygulamasından, tıklayınca sizinle sohbet açan Facebook ve İnstagram reklamları oluşturabilir; görseli, harcamayı, süreyi ve kitleyi seçip ödemeyi Facebook reklam hesabınızın ödeme yöntemiyle yapabilirsiniz. Daha ayrıntılı ayar ve karşılaştırma için Reklam Yöneticisi'ni öneriyoruz."),
      ("WhatsApp Durum'da (Status) reklam verilebilir mi?", "Evet, Reklam Yöneticisi'nde WhatsApp Durum yerleşimini İnstagram Hikâyeler ile birlikte seçerek. Meta'ya göre yerleşim AB ve Birleşik Krallık gibi bazı bölgeler dışında açık; konut, istihdam, finans ve siyaset gibi özel reklam kategorileri bu yerleşimi kullanamıyor."),
      ("WhatsApp reklamı için hangi hedef seçilmeli?", "Meta bu reklamları Etkileşim, Potansiyel Müşteri, Satışlar ve Trafik hedefleriyle destekliyor. Fiyat ve randevu sorusu almak isteyen çoğu yerel işletme için Etkileşim hedefiyle başlamanızı öneriyoruz."),
      ("WhatsApp reklamında hazır mesaj değiştirilebilir mi?", "Evet. Reklamı oluştururken kişinin sohbete dokunduğunda göreceği hazır mesajı düzenleyebilir, isterseniz tek dokunuşla seçilebilen sık sorulan soru butonları ekleyebilirsiniz. Varsayılan metin genel olduğu için reklamınıza göre değiştirmenizi öneriyoruz."),
      ("WhatsApp reklamından gelen mesajlar ücretli mi?", "Ücretsiz WhatsApp Business uygulamasında mesajlaşma için ayrıca ücret ödenmez; reklam bütçesi Meta'ya ödenir. WhatsApp Business Platformu (API) kullanıyorsanız, reklamdan yazan kişiye 24 saat içinde cevap verdiğinizde 72 saatlik ücretsiz mesaj penceresi açılır."),
    ],
  },
  "en": {
    "slug": "click-to-whatsapp-ads",
    "title": "How to create click to WhatsApp ads: step-by-step guide",
    "desc": "How to create click to WhatsApp ads in Ads Manager or the WhatsApp Business app: objective, setup steps, Status placement, greeting message and common mistakes.",
    "answer": "Click-to-WhatsApp ads are Meta ads on Facebook or Instagram that open a WhatsApp chat with your business when someone taps them. To create one, connect your WhatsApp Business number to your Facebook Page, create a campaign in Ads Manager, choose WhatsApp under messaging apps as the conversion location, then customize the prefilled message and FAQ buttons. You can also create a simpler ad right inside the WhatsApp Business app.",
    "body": """
<p>For many customers, the easiest first step with a local business is a WhatsApp message: asking “how much is it?” beats filling in a form or making a call. That's why ads that open a WhatsApp chat are the campaign we set up most often for preschools, beauty salons, real estate offices and shops. This guide explains what click-to-WhatsApp ads are, how to set them up in Ads Manager, which objective to choose and the mistakes we see most.</p>
<h2>What are click-to-WhatsApp ads and where do they appear?</h2>
<p>Meta describes them as a Facebook or Instagram ad that opens a WhatsApp chat with your business (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>). The ad itself runs in Facebook and Instagram feeds, Stories and other Meta placements; when someone taps “Send WhatsApp message”, a chat with you opens on their phone. According to Meta's developer documentation, these ads can use a single image, a video, a carousel or a slideshow (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>WhatsApp itself now carries ads too: in June 2025 Meta announced ads in Status on WhatsApp's Updates tab, shown only there and away from personal chats, with a gradual rollout over several months (<a href="https://about.fb.com/news/2025/06/helping-you-find-more-channels-businesses-on-whatsapp/" target="_blank" rel="noopener">Meta</a>). This guide covers the far more common setup: ads on Facebook and Instagram that send people to WhatsApp.</p>
<h2>Which campaign objective should you choose?</h2>
<p>Meta supports click-to-WhatsApp ads with the Engagement, Leads, Sales and Traffic objectives (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>). Pick based on what you want after the click:</p>
<table>
<thead><tr><th>Your goal</th><th>Objective</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Get price, booking or stock questions</td><td>Engagement (messages)</td><td>Delivery to people likely to start a chat; the first choice for most local businesses</td></tr>
<tr><td>Collect qualified leads from chats</td><td>Leads</td><td>Chats optimized as leads; you need someone following up</td></tr>
<tr><td>Close sales in the chat</td><td>Sales</td><td>Sales tracking must be in place; suits e-commerce and ready-to-buy products</td></tr>
</tbody>
</table>
<p>For most businesses starting out, we begin with Engagement. If you've run an Awareness campaign with a WhatsApp button and wondered why nobody wrote, see [[post:mesaj-gelmiyor|why your Meta ad gets impressions but no messages]].</p>
<h2>How do you set up a click-to-WhatsApp ad step by step?</h2>
<ol>
<li><strong>Connect your WhatsApp Business number to your Page.</strong> Link the WhatsApp Business number that should receive messages to the Facebook Page you advertise from. If several people will answer, decide upfront which phone the number lives on.</li>
<li><strong>Create the campaign.</strong> In Ads Manager, click “Create”, pick the objective from the table above and name the campaign.</li>
<li><strong>Choose WhatsApp as the conversion location.</strong> At ad set level, under conversion, select “Messaging apps” and then WhatsApp (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>).</li>
<li><strong>Set budget and schedule.</strong> WhatsApp Business's setup guide recommends running the ad for at least seven days for best results (same source). Early results fluctuate, so judge on several days of data. To pick a daily amount, use the steps in our [[post:reklam-butcesi|guide to how much to spend on Meta ads]].</li>
<li><strong>Limit the audience to the area you serve.</strong> For a local business, narrow the location to the area around your address; messages from people who can never visit cost both time and budget. WhatsApp Business's setup page says audiences of at least 2–10 million perform best (<a href="https://whatsappbusiness.com/products/create-ads-that-click-to-whatsapp/" target="_blank" rel="noopener">WhatsApp Business</a>); a local business often can't reach that size, so we keep the location tight and avoid narrowing further with interests.</li>
<li><strong>Build the ad and the greeting.</strong> Add the visual, copy and “Send WhatsApp message” button. Then edit the prefilled message people see when the chat opens: Meta's documentation lists the default as “Hello! Can I get more info on this?”, so tailor it to your offer. You can also add FAQ buttons people can tap to send a question (<a href="https://developers.facebook.com/docs/marketing-api/ad-creative/messaging-ads/click-to-whatsapp" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Publish and be ready to reply.</strong> Have saved replies for price, address and availability, plus an automatic greeting, before the ad goes live.</li>
</ol>
<h2>Where can you create click-to-WhatsApp ads: Ads Manager or the WhatsApp Business app?</h2>
<p>Ads Manager isn't the only place. According to WhatsApp's Help Center, you can create Facebook and Instagram ads that lead to a WhatsApp chat from within the WhatsApp Business app, choosing the media, spend, duration and audience, and paying with the same payment method as your Facebook ad account. One detail matters: if you haven't linked your Facebook Page to your WhatsApp Business account, the ads only deliver on Facebook; link the Page to run them on Instagram too (<a href="https://faq.whatsapp.com/491963319630082" target="_blank" rel="noopener">WhatsApp Help Center</a>).</p>
<table>
<thead><tr><th>Where</th><th>When it fits</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Ads Manager</td><td>You want full control over objective, location, placements, budget and tracking, and to compare several ads</td><td>More steps; the walkthrough above uses this route</td></tr>
<tr><td>WhatsApp Business app</td><td>You want to launch a single ad quickly from your phone</td><td>Choices are limited to media, spend, duration and audience; without a linked Page it runs on Facebook only</td></tr>
<tr><td>WhatsApp Status placement</td><td>You also want the ad to appear in WhatsApp's Updates tab</td><td>Chosen in Ads Manager together with Instagram Stories; standalone Status campaigns aren't supported</td></tr>
</tbody>
</table>
<p>For the Status placement, Meta's developer documentation (updated November 2026) lists the rules: WhatsApp Status is only available when Instagram Stories is also selected; single image, single video and carousels of up to 10 cards are supported; and WhatsApp chat is a supported destination. The placement is available globally except in the EU, the UK and a few other countries, and campaigns in special ad categories such as housing, employment, financial products and politics are not eligible (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/ads-in-whatsapp-status" target="_blank" rel="noopener">Meta for Developers</a>). If you advertise real estate, leave Status out of your plan.</p>
<p>We always recommend building the first campaign in Ads Manager: it's the only place where you can clearly compare how many chats each ad brings and what each chat costs. An ad launched from the WhatsApp Business app is a handy backup on days when you're short on time.</p>
<h2>How should you write the greeting and FAQ buttons?</h2>
<p>The first line someone sees in the chat decides whether they hit send. We follow three rules:</p>
<ul>
<li><strong>Match the ad.</strong> If the ad says “January enrollment”, the prefilled message should be “I'd like to know about January enrollment”. You'll also see which ad the chat came from.</li>
<li><strong>Keep it short.</strong> Sending should take one tap; don't ask for names or budgets in the first message.</li>
<li><strong>Use real questions for buttons.</strong> Turn the questions you hear most, such as “What are your prices?”, “Are you open on weekends?”, “Where are you?”, into buttons.</li>
</ul>
<h2>Click-to-WhatsApp ads or lead ads?</h2>
<p>WhatsApp ads suit businesses that can reply to messages quickly during the day: the customer asks right away and you answer right away. If your team sells by calling people back rather than chatting, lead ads may fit better. We compare the two in detail in our [[post:form-reklami|guide to Meta lead ads]], and show a booking-heavy example in our [[post:guzellik|beauty salon Facebook ads guide]].</p>
<h2>What changes if you use the WhatsApp Business API?</h2>
<p>If you manage messages through the WhatsApp Business Platform (API) via software, rather than the free WhatsApp Business app, message pricing comes into play. According to Meta's pricing page, the platform has charged per message since 1 July 2025. When someone messages you from a click-to-WhatsApp ad using the Android or iOS app and you reply within 24 hours, a free entry point window opens for 72 hours, and every message you send during it is free (<a href="https://developers.facebook.com/docs/whatsapp/pricing" target="_blank" rel="noopener">Meta for Developers</a>). One more reason to reply fast on day one.</p>
<h2>What are the most common click-to-WhatsApp ad mistakes?</h2>
<ul>
<li>Adding a WhatsApp button to an Awareness campaign and expecting messages.</li>
<li>Leaving the prefilled message on Meta's generic default.</li>
<li>Targeting a whole country and collecting messages from places you can't serve.</li>
<li>Replying hours later, or the next day.</li>
<li>Not stating clearly what you offer, so people don't know why they should write.</li>
</ul>
<p>If your ad shows as active but gets no impressions at all, the issue is delivery rather than setup; see [[post:gosterilmiyor|why an active Meta ad isn't delivering]].</p>
<h2>Want help setting up WhatsApp ads?</h2>
<p>If you'd like us to set up the objective, location targeting, greeting and message follow-up for you, take a look at our [[services|Meta ad management services]]. If you'd rather learn to run click-to-WhatsApp ads yourself, we build the setup with you on your own account in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Where do you create click-to-WhatsApp ads?", "In Meta Ads Manager, or from within the WhatsApp Business app. The ad runs on Facebook and Instagram, and tapping it opens a WhatsApp chat with your business. To run it on Instagram too, your Facebook Page needs to be linked to your WhatsApp Business account."),
      ("Can I create click-to-WhatsApp ads from the WhatsApp Business app?", "Yes. In the WhatsApp Business app you can create Facebook and Instagram ads that open a chat with you, choosing media, spend, duration and audience, and paying with your Facebook ad account's payment method. For finer control and comparisons, we recommend Ads Manager."),
      ("Can click-to-WhatsApp ads run in WhatsApp Status?", "Yes, by selecting the WhatsApp Status placement in Ads Manager together with Instagram Stories. Meta says it is available outside regions such as the EU and UK, and special ad categories like housing, employment, finance and politics cannot use it."),
      ("Which objective works for WhatsApp ads?", "Meta supports these ads with the Engagement, Leads, Sales and Traffic objectives. For most local businesses that want price and booking questions, we suggest starting with Engagement."),
      ("Can I change the prefilled message?", "Yes. When creating the ad you can edit the message people see when the chat opens and add FAQ buttons they can tap. The default is generic, so tailor it to your offer."),
      ("Are messages from WhatsApp ads free?", "The free WhatsApp Business app has no messaging fee; you pay Meta for the ad itself. On the WhatsApp Business Platform (API), replying within 24 hours to someone who came from the ad opens a 72-hour window of free messages."),
    ],
  },
},
{
  "key": "magaza",
  "date": "2026-12-09",
  "updated": "2026-12-19",
  "minutes": 8,
  "cat": ("Perakende", "Retail"),
  "related": ["guzellik", "form-reklami", "katalog"],
  "tr": {
    "slug": "magaza-reklami-nasil-yapilir",
    "title": "Mağaza reklamı nasıl yapılır? Meta ile yerel müşteri",
    "desc": "Mağaza reklamı nasıl yapılır? Meta'da kampanya hedefi, konum hedefleme, Facebook mağaza konumlarıyla şubeler, mağaza satışını ölçme ve indirim kuralları.",
    "answer": "Mağaza reklamı için Meta Reklam Yöneticisi'nde amacınıza uygun hedefi seçin (çevrede tanınmak için Bilinirlik, stok ve fiyat sorusu almak için mesaj), konumu mağazanızın adresi çevresinde birkaç kilometrelik bir yarıçapla sınırlayın ve reklamda tek bir ürünü ya da kampanyayı adres ve çalışma saatleriyle gösterin. İndirim duyuruyorsanız, 1 Ağustos 2026'dan beri indirim öncesi fiyat olarak son on günde uygulanan en düşük fiyatı gösterebileceğinizi unutmayın.",
    "body": """
<p>Bir giyim mağazası, ayakkabıcı, kırtasiye ya da züccaciye için en değerli müşteri, mağazaya yürüyerek ya da kısa bir yolculukla gelebilecek kişidir. Buna rağmen çoğu mağaza reklama İnstagram'daki bir gönderiyi “Öne Çıkar” ile tüm Türkiye'ye yayarak başlar; beğeni gelir, mağazaya gelen olmaz. Bu yazıda fiziksel mağazalar için Meta'da (Facebook ve İnstagram) reklamı nasıl kurduğumuzu, birden fazla şubeniz varsa nasıl ayırdığımızı, mağazadaki satışı nasıl ölçebileceğinizi ve 2026'da değişen indirim reklamı kurallarını anlatıyoruz.</p>
<h2>Mağaza reklamı için hangi kampanya hedefi seçilmeli?</h2>
<p>Doğru hedef, reklamdan sonra müşterinin ne yapmasını istediğinize bağlıdır. Fiziksel mağazalarda en sık kullandığımız üç kurgu şunlar:</p>
<table>
<thead><tr><th>Amacınız</th><th>Kampanya hedefi</th><th>Ne beklemeli?</th></tr></thead>
<tbody>
<tr><td>Yeni mağazayı ya da sezonu çevrede duyurmak</td><td>Bilinirlik</td><td>Mağaza çevresinde geniş erişim; ziyaret sonradan gelir</td></tr>
<tr><td>“Bu ürün var mı, fiyatı ne?” sorusu almak</td><td>Etkileşim (WhatsApp veya İnstagram mesajı)</td><td>Stok ve fiyat soruları; hızlı cevap gerekir</td></tr>
<tr><td>Online mağazanızdan da satış almak</td><td>Satışlar</td><td>Sitede satın alma; piksel ve ölçüm kurulu olmalı</td></tr>
</tbody>
</table>
<p>Meta'nın geliştirici dokümanında ayrıca bir “mağaza trafiği” hedefi tanımlanıyor: birden fazla mağazası olan ve mağaza konumlarını Facebook'a eklemiş işletmeler bu hedefle fiziksel mağazalarına ziyaretçi çekmeyi amaçlayabiliyor ve reklam, kişiye en yakın mağaza için gösteriliyor (<a href="https://developers.facebook.com/docs/marketing-api/guides/advantage-catalog-ads/store-traffic/" target="_blank" rel="noopener">Meta for Developers</a>). Aynı dokümantasyona göre mağaza ziyareti, konum servisleri açık kullanıcıların verisine dayanan tahmini bir metrik ve yalnızca Meta'nın ölçülebilir olarak onayladığı mağazalar için raporlanıyor (<a href="https://developers.facebook.com/docs/marketing-api/guides/dynamic-ad/store-visits" target="_blank" rel="noopener">Meta for Developers</a>). Bu seçenek her hesapta görünmeyebilir; tek mağazalı işletmelerde biz yukarıdaki üç kurguyla ilerliyoruz.</p>
<h2>Facebook'ta mağaza konumları (store locations) nedir, nasıl eklenir?</h2>
<p>Birden fazla şubeniz varsa Meta'nın mağaza konumları yapısı işinizi kolaylaştırır. Bu yapıda markanızın bir ana sayfası olur ve her mağaza için ona bağlı ayrı bir mağaza sayfası açılır; Meta'nın geliştirici dokümanı bunu “bir restoran zincirindeki her restoranın sayfası” örneğiyle anlatıyor (<a href="https://developers.facebook.com/docs/graph-api/reference/page/locations" target="_blank" rel="noopener">Meta for Developers</a>). Meta'ya göre işletme konumlarınızı Facebook sayfanız üzerinden ekleyip işletme portföyünüze bağladığınızda, mağaza konumlarınızın çevresine yerelleştirilmiş reklamlar yayınlayabiliyorsunuz (<a href="https://www.facebook.com/business/help/344106736167501" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>); Bilinirlik hedefindeki mağaza konumu özellikleriyle her şubenin çevresindeki kişilere ulaşmak da bu yapının sağladığı faydalar arasında sayılıyor (<a href="https://en-gb.facebook.com/business/help/1391317500940221" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</p>
<p>Kurulumu biz genellikle şu sırayla yapıyoruz:</p>
<ol>
<li><strong>Ana sayfayı netleştirin.</strong> Markanızın tek bir ana Facebook sayfası olsun; şubeler için daha önce açılmış dağınık sayfalar varsa hangilerinin gerçekten mağazayı temsil ettiğini listeleyin.</li>
<li><strong>Mağaza sayfası yapısını oluşturun.</strong> Yapı kurulduktan sonra mağazaları tek tek elle ekleyebilir ya da düzenleyebilirsiniz (<a href="https://en-gb.facebook.com/business/help/293042287781370" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Şube sayınız çoksa liste hâlinde hazırlamak zaman kazandırır.</li>
<li><strong>Adres bilgisini eksiksiz girin.</strong> Meta'nın dokümanına göre bir konum sayfasında sokak adresi, şehir ve ülke bilgisi ile enlem-boylam bulunması gerekiyor; her mağazaya sizin belirlediğiniz bir mağaza numarası veriliyor (aynı doküman). Telefon ve çalışma saatlerini de ekleyin.</li>
<li><strong>Yalnızca gerçek mağazaları ekleyin.</strong> Meta, sayfaların gerçek bir fiziksel adrese bağlı olmasını, sahte ya da sanal konumlar için sayfa açılmamasını şart koşuyor (aynı doküman). Kapanan şubeyi kalıcı olarak kapalı işaretleyin.</li>
<li><strong>Konumları işletme portföyüne bağlayın.</strong> Böylece reklam kurarken şubeleri ayrı ayrı seçip her birinin çevresine reklam verebilirsiniz.</li>
</ol>
<p>Tek mağazanız varsa bu yapıya gerek yok: sayfanızdaki adresin ve çalışma saatlerinin doğru olması ve reklamda yarıçap hedeflemesi kullanmanız yeterli. Şubeleriniz arasında müşterinin hangisini tercih ettiğini öğrenmek isterseniz, Meta form reklamlarına mağaza bulucu eklenebildiğini de not edin (<a href="https://en-gb.facebook.com/business/help/1434879666593471" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>); formun kendisini nasıl kuracağınızı [[post:form-reklami|Meta form reklamı nasıl yapılır]] yazımızda anlattık.</p>
<h2>Mağaza reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Tek bir mesaj seçin.</strong> Yeni sezon, tek bir ürün grubu ya da süreli bir kampanya: her reklam tek bir şeyi anlatsın. Mağazadaki her şeyi aynı reklama sığdırmak, hiçbirini akılda bırakmaz.</li>
<li><strong>Hedefi belirleyin.</strong> Yukarıdaki tabloya göre çoğu tek şubeli mağaza için mesaj hedefi, açılış ve sezon duyurularında Bilinirlik yeterlidir.</li>
<li><strong>Konumu mağazanın çevresiyle sınırlayın.</strong> Reklam Yöneticisi'nde mağazanızın adresine iğne bırakıp yarıçap verin. Meta'nın dokümanına göre bir adres çevresindeki yarıçap 1 ile 80 kilometre arasında seçilebiliyor ve konum hedeflemesi varsayılan olarak hem o bölgede yaşayanları hem de yakın zamanda orada bulunmuş kişileri kapsıyor (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). Şehir içindeki bir mahalle mağazası için birkaç kilometre çoğu zaman yeterlidir; AVM'deki bir mağaza için yarıçapı biraz genişletebilirsiniz.</li>
<li><strong>Şubeleri ayırın.</strong> Birden fazla mağazanız varsa mağaza konumlarını ekledikten sonra her şube için ayrı reklam seti açın ve metinde o şubenin semtini yazın. Meta da birden fazla konumu yarıçapla hedeflerken hata alınabileceğini belirtip her konum için ayrı reklam öneriyor (aynı doküman). Böylece hangi şubenin reklamı daha çok mesaj ya da ziyaret getiriyor, ayrı ayrı görürsünüz.</li>
<li><strong>Mağazayı gösterin.</strong> Raflarınız, vitrininiz, ekibiniz ve ürünün elde nasıl durduğunu gösteren kısa bir video, stok görsellerden daha çok güven verir. Ürün fotoğrafının yanına fiyatı yazın.</li>
<li><strong>Adres ve çalışma saatlerini yazın.</strong> Metnin sonunda semt, mağaza adı ve açık olduğunuz saatler olsun. Kişi “nerede bu?” diye sormadan karar verebilmeli.</li>
<li><strong>Mesajlara hızlı dönün.</strong> Stok, beden, renk ve adres için hazır cevaplar hazırlayın. Mağazada çalışan ekibin telefondan mesajlara bakabileceği saatleri baştan belirleyin.</li>
</ol>
<p>Mağaza çevresine yarıçapla hedeflenen benzer bir yerel kurguyu hizmet işletmeleri için [[post:guzellik|güzellik salonu reklamı nasıl yapılır]] yazımızda ayrıntılı anlattık.</p>
<h2>Mağazadaki satışın reklamdan geldiğini nasıl anlarsınız?</h2>
<p>Fiziksel mağazanın en zor tarafı ölçümdür: kişi reklamı görür, iki gün sonra mağazaya gelip nakit öder. Bunu takip etmek için üç yol kullanıyoruz:</p>
<ul>
<li><strong>Reklama özel kod ya da cümle:</strong> “Kasada GLR10 deyin” gibi bir kod, reklamdan gelenleri kasada saymanın en basit yoludur. Kodun sağladığı faydayı ve süresini reklamda açıkça yazın.</li>
<li><strong>Mesaj kayıtları:</strong> Mesaj hedefli reklamlarda kim yazdı, kim mağazaya geldi, basit bir listede tutulabilir.</li>
<li><strong>Mağaza satışını Meta'ya göndermek:</strong> Meta, çevrim dışı ve fiziksel mağaza etkinliklerini göndermek için önerdiği yolun Dönüşüm API olduğunu belirtiyor; bu etkinliklerde kaynak olarak “physical_store” gönderiliyor ve mağaza işlemlerinin gerçekleştikten sonraki 62 gün içinde yüklenmesi gerekiyor (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/offline-events" target="_blank" rel="noopener">Meta for Developers</a>). Bunun için kasa ya da sadakat sisteminizde müşteri telefonu veya e-postası gibi, kişisel verileri koruma mevzuatına uygun toplanmış bir eşleştirme bilgisi olmalıdır. Dönüşüm API'nin ne olduğunu ve piksel ile farkını [[post:donusum-api|Meta Dönüşüm API nedir]] yazımızda anlattık.</li>
</ul>
<h2>2026'da indirim reklamlarında neler değişti?</h2>
<p>Perakende reklamlarının büyük kısmı indirim duyurusudur ve bu alanda kurallar 2026'da değişti. Ticaret Bakanlığı'nın açıklamasına göre Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği'ndeki değişiklikler 1 Temmuz 2026 tarihli ve 33297 sayılı Resmî Gazete'de yayımlandı ve 1 Ağustos 2026'da yürürlüğe girdi (<a href="https://ticaret.gov.tr/haberler/aldaticici-reklam-ve-haksiz-ticari-uygulamalarla-mucadelede-yeni-donem-basliyor" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>). Mağazaları en çok ilgilendiren başlıklar:</p>
<ul>
<li><strong>İndirim öncesi fiyat:</strong> İndirimin başlangıç tarihinden önceki son on gün içinde uygulanan en düşük fiyat, üzeri çizilerek indirimden önceki fiyat olarak gösterilebiliyor. Meyve, sebze gibi çabuk bozulan ürünlerde ve hizmetlerde indirimli fiyattan bir önceki fiyat esas alınıyor.</li>
<li><strong>Şartlı kampanyalar:</strong> “İkinci ürüne yüzde 50” ya da “500 TL üzerine hediye” gibi, indirimi veya faydayı bir şarta bağlayan reklamlar da indirimli satış reklamı kurallarına tabi.</li>
<li><strong>Fenomen iş birlikleri:</strong> Kazanç, indirimli ürün ya da etkinliğe katılım karşılığı yapılan paylaşımlarda “reklam” veya “tanıtım” ibaresi kullanılması zorunlu (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>).</li>
</ul>
<p>Pratikte reklam görselinde üstü çizili bir fiyat kullanacaksanız, kampanya başlamadan önceki on günün fiyat geçmişini kasa sisteminizden ya da etiket kayıtlarınızdan saklamanızı öneriyoruz. Emin olmadığınız bir kampanya kurgusunda reklamı yayına almadan önce hukuki destek alın.</p>
<h2>Online mağazanız da varsa ne yapmalısınız?</h2>
<p>Ürünleriniz bir e-ticaret sitesinde de satılıyorsa, mağaza reklamlarının yanında ürünlerinizi bir kataloğa yükleyip ilgilenen kişilere otomatik göstermek iyi bir tamamlayıcıdır; kurulumunu [[post:katalog|Meta katalog reklamı nasıl yapılır]] rehberimizde adım adım anlattık. Sitenizi ziyaret edip almayan kişilere yeniden ulaşmak için de [[post:yeniden-hedefleme|Meta'da yeniden hedefleme]] yazımıza bakabilirsiniz.</p>
<h2>Mağaza reklamında en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Konumu tüm şehre ya da tüm ülkeye açık bırakmak; mağazaya gelemeyecek kişilerden beğeni ve ilgisiz mesaj toplamak.</li>
<li>Reklamda adres, semt ve çalışma saatlerini yazmamak.</li>
<li>Tüm şubeleri tek reklam setinde toplayıp hangi şubenin işe yaradığını görememek.</li>
<li>Gerçekte uygulanmamış bir “eski fiyatı” üstü çizili göstermek.</li>
<li>Gelen stok ve fiyat sorularına saatler sonra dönmek.</li>
</ul>
<h2>Mağaza reklamlarınızı birlikte kuralım mı?</h2>
<p>Şubelerinize göre konum kurgusunu, mesaj akışını ve mağaza satışı ölçümünü sizin için kurmamızı isterseniz [[services|perakende işletmeleri için Meta reklam yönetimi]] hizmetimize göz atın. Reklamları kendiniz yönetmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kurulumu kendi hesabınız üzerinde eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Mağaza reklamında konum ne kadar geniş olmalı?", "Meta'da bir adres çevresine 1 ile 80 kilometre arasında yarıçap verilebiliyor. Mahalle mağazası için birkaç kilometreyle başlamanızı, AVM'deki ya da bölgesel bir mağaza için yarıçapı biraz genişletmenizi öneriyoruz."),
      ("Birden fazla şubem var, tek reklam yeter mi?", "Her şube için ayrı reklam seti açmanızı öneriyoruz. Böylece metinde şubenin semtini yazabilir ve hangi şubenin reklamının daha çok mesaj ya da ziyaret getirdiğini ayrı ayrı görebilirsiniz."),
      ("Mağazadaki satışı Meta reklamlarına bağlayabilir miyim?", "Evet. Meta, fiziksel mağaza satışlarını Dönüşüm API ile göndermeyi öneriyor; işlemlerin gerçekleştikten sonraki 62 gün içinde yüklenmesi gerekiyor. Daha basit bir yol olarak reklama özel bir kodu kasada sorabilirsiniz."),
      ("İndirim reklamında eski fiyat olarak hangi fiyatı yazmalıyım?", "1 Ağustos 2026'dan beri indirimin başlangıcından önceki son on günde uygulanan en düşük fiyat, üzeri çizilerek indirim öncesi fiyat olarak gösterilebiliyor. Çabuk bozulan ürünlerde ve hizmetlerde indirimli fiyattan bir önceki fiyat esas alınıyor."),
      ("Facebook'ta mağaza konumları nasıl eklenir?", "Markanızın ana sayfası altında bir mağaza sayfası yapısı oluşturup her şubeyi adres, enlem-boylam, telefon ve çalışma saatleriyle ekliyorsunuz. Yapı kurulduktan sonra mağazalar elle eklenip düzenlenebiliyor; konumları işletme portföyünüze bağladığınızda şubelerin çevresine yerel reklam verebiliyorsunuz."),
      ("Tek mağazam var, mağaza konumları yapısına ihtiyacım var mı?", "Hayır. Tek mağazada sayfanızdaki adresin ve çalışma saatlerinin doğru olması, reklamda da mağaza çevresine yarıçap hedeflemesi kullanmanız yeterlidir. Mağaza sayfası yapısı birden fazla şubesi olan işletmeler içindir."),
      ("Mağaza için Facebook mu İnstagram mı daha iyi?", "İkisi de Meta Reklam Yöneticisi'nden tek kampanyayla yönetilir. Yerleşimleri otomatik bırakıp hangi platformdan mesaj geldiğini raporlardan izlemek, baştan birini seçmekten daha sağlıklıdır."),
    ],
  },
  "en": {
    "slug": "facebook-ads-for-retail-stores",
    "title": "Facebook ads for retail stores: a local guide",
    "desc": "Facebook for retail: advertise a store on Facebook and Instagram, set up Facebook store locations for branches, target by radius and measure in-store sales.",
    "answer": "To advertise a physical store on Meta, pick the objective that matches your goal (Awareness to get known locally, messages to get stock and price questions), limit targeting to a radius of a few kilometers around your store's address, and show one product or offer with your address and opening hours. If you sell online too, add catalog ads, and send in-store sales back to Meta through the Conversions API to measure results.",
    "body": """
<p>For a clothing shop, shoe store, stationer or homeware store, the most valuable customer is someone who can walk in or get there with a short trip. Yet most stores start advertising by boosting an Instagram post to the whole country: the likes come in, the foot traffic doesn't. Here's how we set up Meta (Facebook and Instagram) ads for physical stores, how we split campaigns across branches, how you can measure in-store sales, and what changed for discount ads in Turkey in 2026.</p>
<h2>Which campaign objective should a retail store use?</h2>
<p>The right objective depends on what you want people to do after seeing the ad. These are the three setups we use most for physical stores:</p>
<table>
<thead><tr><th>Your goal</th><th>Campaign objective</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Announce a new store or season locally</td><td>Awareness</td><td>Broad reach around the store; visits follow later</td></tr>
<tr><td>Get “do you have this, how much is it?” questions</td><td>Engagement (WhatsApp or Instagram messages)</td><td>Stock and price questions; you need to reply fast</td></tr>
<tr><td>Also sell through your online store</td><td>Sales</td><td>Online purchases; Pixel and tracking must be set up</td></tr>
</tbody>
</table>
<p>Meta's developer documentation also describes a store traffic objective: businesses with multiple stores that have added their store locations to Facebook can use it to drive foot traffic, and the ad is shown for the store closest to the viewer (<a href="https://developers.facebook.com/docs/marketing-api/guides/advantage-catalog-ads/store-traffic/" target="_blank" rel="noopener">Meta for Developers</a>). According to the same documentation, store visits are an estimated metric based on data from people with location services enabled, reported only for stores Meta confirms as measurable (<a href="https://developers.facebook.com/docs/marketing-api/guides/dynamic-ad/store-visits" target="_blank" rel="noopener">Meta for Developers</a>). It may not be available in every account; for single-location stores we stick to the three setups above.</p>
<h2>What are Facebook store locations and how do you add them?</h2>
<p>If you run more than one branch, Meta's store locations setup makes life easier. Your brand keeps one main Page, and each store gets its own store Page linked to it; Meta's developer documentation describes this as "pages for each restaurant in a chain of restaurants" (<a href="https://developers.facebook.com/docs/graph-api/reference/page/locations" target="_blank" rel="noopener">Meta for Developers</a>). According to Meta, once you add business locations through your Facebook Page and link them to your business portfolio, you can run localized ads targeted around your store locations (<a href="https://www.facebook.com/business/help/344106736167501" target="_blank" rel="noopener">Meta Business Help Center</a>). Reaching people near each branch with Store Location features in the Awareness objective is listed among the benefits of store Pages (<a href="https://en-gb.facebook.com/business/help/1391317500940221" target="_blank" rel="noopener">Meta Business Help Centre</a>).</p>
<p>This is the order we usually follow:</p>
<ol>
<li><strong>Settle on one main Page.</strong> Your brand should have a single main Facebook Page. If branches already have scattered Pages, list which ones genuinely represent a store.</li>
<li><strong>Create the store Pages structure.</strong> Once the structure exists, you can add or edit stores manually (<a href="https://en-gb.facebook.com/business/help/293042287781370" target="_blank" rel="noopener">Meta Business Help Centre</a>). With many branches, preparing them as a list saves time.</li>
<li><strong>Enter complete addresses.</strong> Meta's documentation says a location Page needs a street address, city and country plus latitude and longitude, and each store gets a store number you define (same documentation). Add the phone number and opening hours too.</li>
<li><strong>Only add real stores.</strong> Meta requires Pages to be tied to a real physical address, not fake or virtual places (same documentation). Mark closed branches as permanently closed.</li>
<li><strong>Link the locations to your business portfolio.</strong> You can then pick branches one by one when setting up ads and advertise around each.</li>
</ol>
<p>With a single store you don't need this structure: an accurate address and opening hours on your Page plus radius targeting in your ads are enough. If you want to know which branch people prefer, Meta also lets you add a store locator to lead ads with instant forms (<a href="https://en-gb.facebook.com/business/help/1434879666593471" target="_blank" rel="noopener">Meta Business Help Centre</a>); we explain how to build the form itself in our [[post:form-reklami|guide to Facebook lead ads and instant forms]].</p>
<h2>How do you set up ads for a physical store, step by step?</h2>
<ol>
<li><strong>Pick one message.</strong> A new season, one product line or a time-limited offer: each ad should say one thing. Cramming the whole store into one ad makes none of it memorable.</li>
<li><strong>Choose the objective.</strong> Using the table above, messages work for most single stores, and Awareness for openings and season launches.</li>
<li><strong>Limit the location to the area around the store.</strong> In Ads Manager, drop a pin on your address and set a radius. Meta's documentation says the radius around an address can be 1 to 80 kilometers, and location targeting by default covers both people who live in the area and people recently there (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). A few kilometers is usually enough for a neighborhood store; widen it a little for a mall store.</li>
<li><strong>Split branches.</strong> If you have several stores, add your store locations and create one ad set per branch and name the neighborhood in the copy. Meta also notes that radius targeting across multiple locations can trigger errors and recommends one ad per location (same documentation). You'll also see which branch's ads bring in more messages or visits.</li>
<li><strong>Show the store.</strong> A short video of your shelves, window, team and how the product looks in hand builds more trust than stock images. Put the price next to the product.</li>
<li><strong>Add your address and opening hours.</strong> End the copy with the neighborhood, store name and hours, so people can decide without asking “where is this?”.</li>
<li><strong>Reply to messages quickly.</strong> Prepare saved replies for stock, sizes, colors and directions, and agree upfront when staff on the shop floor will check messages.</li>
</ol>
<p>We cover a similar local, radius-based setup for service businesses in our [[post:guzellik|guide to beauty salon Facebook ads]].</p>
<h2>How do you know an in-store sale came from an ad?</h2>
<p>Measurement is the hardest part for physical retail: someone sees the ad, walks in two days later and pays in cash. We use three approaches:</p>
<ul>
<li><strong>An ad-only code or phrase:</strong> “Mention GLR10 at the till” is the simplest way to count ad-driven customers at checkout. State clearly what the code gives and for how long.</li>
<li><strong>Message logs:</strong> With message ads, you can keep a simple list of who wrote and who came in.</li>
<li><strong>Sending store sales to Meta:</strong> Meta describes the Conversions API as its recommended way to send offline and physical store events; these events use “physical_store” as the action source, and store transactions should be uploaded within 62 days of the conversion (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/offline-events" target="_blank" rel="noopener">Meta for Developers</a>). You'll need a matching key from your till or loyalty system, such as a customer phone number or email collected in line with data protection law. We explain the Conversions API and how it differs from the Pixel in [[post:donusum-api|Meta Conversions API vs Pixel]].</li>
</ul>
<h2>What changed for discount ads in Turkey in 2026?</h2>
<p>Much of retail advertising is about discounts, and the rules changed in 2026. According to Turkey's Ministry of Trade, amendments to the Regulation on Commercial Advertising and Unfair Commercial Practices were published in the Official Gazette No. 33297 on 1 July 2026 and took effect on 1 August 2026 (<a href="https://ticaret.gov.tr/haberler/aldaticici-reklam-ve-haksiz-ticari-uygulamalarla-mucadelede-yeni-donem-basliyor" target="_blank" rel="noopener">Ministry of Trade</a>). The points that matter most for stores:</p>
<ul>
<li><strong>Pre-discount price:</strong> The lowest price applied in the ten days before the discount starts can be shown, struck through, as the pre-discount price. For perishables such as fruit and vegetables, and for services, the price just before the discounted price applies.</li>
<li><strong>Conditional offers:</strong> Ads that tie a discount or benefit to a condition, such as “50% off the second item” or “a gift over 500 TL”, are also subject to the discount advertising rules.</li>
<li><strong>Influencer collaborations:</strong> Posts made in return for payment, discounted products or event access must carry the word “reklam” (advertisement) or “tanıtım” (promotion) (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">Ministry of Trade</a>).</li>
</ul>
<p>In practice, if your creative shows a struck-through price, keep the price history for the ten days before the offer starts from your till system or shelf-label records. If you're unsure about an offer, get legal advice before the ad goes live.</p>
<h2>What if you also have an online store?</h2>
<p>If your products also sell on an e-commerce site, catalog ads are a good complement to store ads: they show your products automatically to people likely to be interested. We walk through the setup in our [[post:katalog|Meta catalog ads setup guide]]. To reach people who visited your site but didn't buy, see our [[post:yeniden-hedefleme|guide to Facebook retargeting ads]].</p>
<h2>What are the most common retail store ad mistakes?</h2>
<ul>
<li>Leaving the location open to the whole city or country and collecting likes and irrelevant messages from people who'll never visit.</li>
<li>Leaving the address, neighborhood and opening hours out of the ad.</li>
<li>Putting all branches in one ad set and not seeing which one works.</li>
<li>Striking through an “old price” that was never actually charged.</li>
<li>Replying to stock and price questions hours later.</li>
</ul>
<h2>Want help with your store ads?</h2>
<p>If you'd like us to set up location targeting by branch, the message flow and in-store sales measurement, take a look at our [[services|Meta ad management for retail businesses]]. If you'd rather run the ads yourself, we build the setup with you on your own account in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("How wide should the location radius be for a store?", "Meta lets you set a radius of 1 to 80 kilometers around an address. We suggest starting with a few kilometers for a neighborhood store and widening it a little for a mall or regional store."),
      ("I have several branches. Is one ad enough?", "We recommend a separate ad set per branch. That way you can name the neighborhood in the copy and see which branch's ads bring in more messages or visits."),
      ("Can I connect in-store sales to Meta ads?", "Yes. Meta recommends sending physical store sales through the Conversions API, uploaded within 62 days of the transaction. A simpler option is an ad-only code that staff ask for at checkout."),
      ("How do I add store locations on Facebook?", "Create a store Pages structure under your brand's main Page and add each branch with its address, latitude and longitude, phone number and opening hours. Once the structure exists, stores can be added and edited manually; linking the locations to your business portfolio lets you run local ads around each branch."),
      ("Do I need store locations if I only have one store?", "No. For a single store, an accurate address and opening hours on your Page plus radius targeting around the store are enough. The store Pages structure is meant for businesses with several branches."),
      ("Which price can I show as the old price in a discount ad in Turkey?", "Since 1 August 2026, the lowest price applied in the ten days before the discount starts can be shown, struck through, as the pre-discount price. For perishables and services, the price just before the discounted price applies."),
    ],
  },
},
{
  "key": "form-reklami",
  "date": "2026-12-08",
  "updated": "2026-12-23",
  "minutes": 9,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["anaokulu-rehber", "emlak", "donusum-api"],
  "tr": {
    "slug": "meta-form-reklami-nasil-yapilir",
    "title": "Meta form reklamı nasıl yapılır? Kurulum ve form örneği",
    "desc": "Facebook ve İnstagram form reklamı nasıl yapılır? Anında form örneği, soru türleri, randevu sorusu, gizlilik metni, formları indirme ve geri dönüş adım adım.",
    "answer": "Meta form reklamı yapmak için Reklam Yöneticisi'nde Potansiyel Müşteri hedefli bir kampanya açın, dönüşüm yeri olarak anında formu seçin ve kısa bir form hazırlayın: ad, telefon ve en fazla bir iki eleme sorusu, gizlilik politikası linki ve teşekkür ekranı. Gelen formları Meta Business Suite'teki Potansiyel Müşteri Merkezi'nden indirin ya da CRM'inize bağlayın ve formu bırakan kişiyi aynı gün arayın.",
    "body": """
<p>Form reklamı, Meta'da “potansiyel müşteri reklamı” ya da “anında form” olarak da geçer: kullanıcı reklamdaki butona dokunur, sitenize gitmeden Facebook veya İnstagram içinde açılan kısa bir formu doldurur, bilgileri size ulaşır. Siteniz yoksa ya da yavaşsa, telefonla geri dönüş yapan bir işletmeyseniz bu format çok işe yarar. Bu yazıda form reklamını nasıl kurduğumuzu, formu nasıl kısa ama seçici tuttuğumuzu ve gelen kayıtları nasıl takip ettiğimizi anlatıyoruz.</p>
<h2>Meta form reklamı nedir, nasıl çalışır?</h2>
<p>Meta'nın geliştirici dokümanına göre potansiyel müşteri reklamları, insanlara işletmenizden bilgi almak için hızlı ve gizliliğe duyarlı bir kayıt yolu sunar; form mobil uyumludur ve kişinin Facebook'ta zaten paylaştığı bilgileri kullanır (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). Yani ad, e-posta ya da telefon gibi alanlar çoğu zaman önceden dolu gelir, kullanıcı yalnızca kontrol edip gönderir. Aynı dokümana göre form reklamıyla gelen kayıtlar Facebook sayfanıza aittir; reklamı İnstagram'da da göstermek istiyorsanız İnstagram hesabınızın bağlı olması gerekir.</p>
<h2>Form reklamı mı, mesaj reklamı mı?</h2>
<p>İkisi de “talep toplama” işine yarar ama farklı çalışır:</p>
<table>
<thead><tr><th></th><th>Form reklamı</th><th>Mesaj reklamı</th></tr></thead>
<tbody>
<tr><td>Kullanıcı ne yapar?</td><td>Ad ve telefonunu bırakır</td><td>WhatsApp, Messenger veya İnstagram'dan yazar</td></tr>
<tr><td>Size kalan iş</td><td>Formu bırakanı aramak</td><td>Mesaja hızlı cevap vermek</td></tr>
<tr><td>Güçlü yanı</td><td>Kayıtlar düzenli bir listede birikir, CRM'e aktarılabilir</td><td>Sorular anında cevaplanır, sohbet hemen başlar</td></tr>
<tr><td>Kime uygun?</td><td>Telefonla satış yapan, randevu veren işletmeler</td><td>Gün içinde mesajlara dönebilen işletmeler</td></tr>
</tbody>
</table>
<p>Anaokulu, emlak ve güzellik gibi sektörlerde ikisini de kullanıyoruz; seçimi ekibin nasıl çalıştığı belirliyor. Anaokulları için bu karşılaştırmayı [[post:anaokulu-rehber|anaokulu reklamı nasıl yapılır]] rehberimizde, emlakçılar için [[post:emlak|emlak reklamı rehberimizde]] sektöre göre ayrıca anlattık. Mesaj tarafını seçerseniz kurulumu [[post:whatsapp-reklami|WhatsApp reklamı nasıl yapılır]] yazımızda adım adım anlattık.</p>
<h2>Meta form reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Hedefi seçin.</strong> Reklam Yöneticisi'nde yeni kampanya açıp <strong>Potansiyel Müşteri</strong> hedefini seçin. Reklam seti düzeyinde dönüşüm yeri olarak “Anında formlar”ı işaretleyin (<a href="https://www.facebook.com/business/help/761812391313386" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</li>
<li><strong>Kitleyi ve konumu belirleyin.</strong> Yerel bir işletmeyseniz hizmet verdiğiniz bölgeyle sınırlayın. Form doldurmak kolay olduğu için gereksiz geniş bir kitle, ilgisiz kayıt demektir.</li>
<li><strong>Form türünü seçin.</strong> Meta form oluştururken daha fazla kayıt mı (hacim) yoksa daha bilinçli kayıt mı (yüksek niyet) istediğinizi sorar. Yüksek niyet seçeneği, gönderimden önce kişinin bilgilerini kontrol ettiği bir onay adımı ekler. Telefonla dönüş yapacaksanız çoğu zaman bu seçeneği tercih ediyoruz.</li>
<li><strong>Giriş ekranını yazın.</strong> Kısa bir başlık ve kullanıcının formu doldurunca ne olacağını anlatan bir iki cümle yeterlidir: “Formu bırakın, aynı gün sizi arayıp ziyaret saati planlayalım” gibi.</li>
<li><strong>Soruları az tutun.</strong> Ad ve telefon çoğu iş için yeterlidir. Üstüne yalnızca bir iki eleme sorusu ekleyin: “Ne zaman başlamak istiyorsunuz?”, “Hangi ilçedesiniz?” gibi. Her ek soru formu bırakmayı zorlaştırır.</li>
<li><strong>Gizlilik politikası ve onay metnini ekleyin.</strong> Meta, form oluştururken işletmenizin gizlilik politikasının linkini ister. Türkiye'de kişisel veri topladığınız için 6698 sayılı Kişisel Verilerin Korunması Kanunu'nun 10. maddesindeki aydınlatma yükümlülüğü de geçerlidir (<a href="https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6698&MevzuatTur=1&MevzuatTertip=5" target="_blank" rel="noopener">Mevzuat Bilgi Sistemi</a>); linklediğiniz metin bu aydınlatmayı içermeli. Gerekirse forma özel bir onay kutusu ekleyebilirsiniz; Meta bu kutuların yanıtlarını kayıtla birlikte saklar (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving.md" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Teşekkür ekranını kullanın.</strong> Formu bırakan kişiye ne zaman aranacağını söyleyin; WhatsApp ya da web sitesi butonu ekleyerek hemen iletişime geçmek isteyenlere yol açın.</li>
<li><strong>Reklamı hazırlayın ve yayına alın.</strong> Görsel, metin ve formun giriş ekranı aynı teklifi anlatmalı. Reklamda “ücretsiz deneme dersi” yazıp formda farklı bir şey sormak, formu yarıda bırakma sebebidir.</li>
</ol>
<h2>Örnek bir anında form nasıl görünür?</h2>
<p>“Formu nasıl kurgulamalıyım?” sorusuna en kısa cevap, ekran ekran bir örnek. Aşağıdaki tabloda bir anaokulunun kayıt dönemi için hazırlayabileceği bir anında formu gösteriyoruz; metinler yalnızca örnektir, kendi teklifinize göre değiştirin:</p>
<table>
<thead><tr><th>Form ekranı</th><th>Örnek içerik</th></tr></thead>
<tbody>
<tr><td>Giriş ekranı</td><td>“2027 kayıtları başladı. Formu bırakın, okulumuzu gezmek için size uygun saati birlikte planlayalım.”</td></tr>
<tr><td>Önceden dolu sorular</td><td>Ad soyad ve telefon numarası</td></tr>
<tr><td>Eleme sorusu (çoktan seçmeli)</td><td>“Çocuğunuz hangi yaş grubunda?” 2–3 yaş / 3–4 yaş / 4–5 yaş</td></tr>
<tr><td>Randevu sorusu</td><td>“Okul ziyareti için size uygun gün ve saat”</td></tr>
<tr><td>Gizlilik</td><td>KVKK aydınlatma metnini de içeren gizlilik politikası linki</td></tr>
<tr><td>Tamamlama ekranı</td><td>“Teşekkürler! Bugün içinde sizi arayacağız.” + WhatsApp butonu</td></tr>
</tbody>
</table>
<p>Bu yapı, formu iki dakikadan kısa sürede doldurulabilir tutarken arayacağınız kişi hakkında ihtiyacınız olan iki bilgiyi (yaş grubu ve uygun zaman) önceden verir. Velilere yönelik reklamın diğer adımlarını [[post:anaokulu|anaokulu reklamında doğru veliye ulaşmak]] yazımızda anlattık.</p>
<h2>Formda hangi alanları ve soru türlerini kullanabilirsiniz?</h2>
<p>Meta'nın geliştirici dokümanında yer alan başlıca soru türleri şunlar (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create" target="_blank" rel="noopener">Meta for Developers</a>):</p>
<ul>
<li><strong>Önceden dolu iletişim alanları:</strong> ad soyad (ya da ad ve soyad ayrı ayrı), e-posta ve telefon gibi alanlar, kişinin Meta'da paylaştığı bilgilerle doldurulur.</li>
<li><strong>Özel sorular:</strong> kendi yazdığınız sorular; seçenek eklerseniz çoktan seçmeli soru olarak gösterilir. Eleme sorusunu bu türle hazırlıyoruz.</li>
<li><strong>Randevu sorusu:</strong> kişiye sınırlı saat seçenekleriyle bir tarih ve saat seçici gösterir; altına “Sizi arayıp randevunuzu teyit edeceğiz” gibi bir açıklama eklenebilir. Güzellik salonu, klinik ve okul ziyareti gibi randevulu işler için uygundur.</li>
<li><strong>Mağaza bulucu:</strong> kişinin size en yakın şubeyi seçmesini sağlar; kullanmak için Facebook'ta mağaza sayfaları yapısı kurulmuş olmalıdır. Şubeli işletmeler için bu yapıyı [[post:magaza|mağaza reklamı nasıl yapılır]] yazımızda anlattık.</li>
</ul>
<p>Aynı dokümana göre form varsayılan olarak kayıt sayısı (hacim) için optimize edilir; yüksek niyet ayarı ise kişinin göndermeden önce cevaplarını gözden geçirip onayladığı bir adım ekler. Tamamlama ekranına bir dosya indirme butonu da eklenebilir; bu, katalog ya da fiyat listesi karşılığında form toplayan işletmeler için kullanışlıdır.</p>
<h2>Yayındaki bir formu değiştirebilir veya silebilir misiniz?</h2>
<p>Formu yayına aldıktan sonra soru eklemek ya da metni baştan değiştirmek istediğinizde biz eski formu düzenlemek yerine kopyasını alıp yeni bir sürüm hazırlıyor ve reklama bu yeni formu bağlıyoruz; böylece hangi formun kaç kayıt getirdiği karışmaz. Eski formu silemezsiniz: Meta formların silinmesini desteklemez, yalnızca arşivlenmesine izin verir. Arşivlenen form Formlar Kütüphanesi'nde varsayılan olarak gizlenir ve reklamda kullanılamaz, ancak istenirse yeniden etkinleştirilebilir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<h2>Gelen formları nereden görür, nasıl takip edersiniz?</h2>
<p>Meta, kayıtlara ulaşmak için üç yol sunuyor: Meta Business Suite'teki Potansiyel Müşteri Merkezi'nden kayıtları yönetip indirebilir, CRM'inizi webhook ile bağlayıp kayıtları gerçek zamanlıya yakın alabilir ya da Graph API ile toplu çekebilirsiniz (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). Webhook bildirimleri birkaç dakikaya kadar gecikebilir. Küçük işletmeler için en pratik yol, Potansiyel Müşteri Merkezi'ni her gün belirli saatlerde kontrol edip arama listesi çıkarmaktır; kayıt sayısı arttıkça CRM entegrasyonuna geçmek mantıklı olur.</p>
<p>Unutmayın: form reklamında satış formla değil, telefonla kazanılır. Biz form bırakanı ilk birkaç saat içinde aramayı, ulaşılamayan kişiye aynı gün kısa bir mesaj atmayı öneriyoruz.</p>
<h2>Form kalitesi nasıl artırılır?</h2>
<p>Form reklamlarında en sık şikâyet “çok form geliyor ama telefonu açan yok” olur. Kaliteyi artırmak için şunları yapıyoruz:</p>
<ul>
<li><strong>Eleme sorusu ekleyin:</strong> Tek bir çoktan seçmeli soru, ilgisiz kayıtları ayıklar.</li>
<li><strong>Yüksek niyet form türünü seçin:</strong> Onay adımı, yanlışlıkla gönderilen formları azaltır.</li>
<li><strong>Sonuçları Meta'ya geri bildirin:</strong> Meta, kayıtlarınızla ilgili CRM verisini (ör. “arandı”, “randevu aldı”, “satışa döndü”) geri gönderdiğinizde daha kaliteli kayıtlar için optimizasyon yapılabileceğini belirtiyor (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). Bu veri aktarımı Dönüşüm API ile yapılır; altyapısını [[post:donusum-api|Meta Dönüşüm API nedir]] yazımızda anlattık.</li>
<li><strong>Formu açıp doldurmayanlara yeniden ulaşın:</strong> Formunuzu açan ya da dolduran kişilerden özel hedef kitle oluşturabilirsiniz; nasıl yapılacağını [[post:yeniden-hedefleme|Meta'da yeniden hedefleme]] rehberimizde gösterdik.</li>
</ul>
<h2>Form reklamında en sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Formda altı yedi soru sormak; kayıt sayısını düşürür.</li>
<li>Gizlilik politikası linkini genel bir sayfaya ya da ana sayfaya vermek.</li>
<li>Formları haftada bir indirmek; kişi sizi unutmuş olur.</li>
<li>Yalnızca form başına maliyete bakmak; asıl ölçü, kaç formun görüşmeye ve satışa döndüğüdür.</li>
</ul>
<h2>Form reklamlarınızı birlikte kuralım mı?</h2>
<p>Form akışını, eleme sorularını ve CRM bağlantısını sizin için kurmamızı isterseniz [[services|Meta reklam yönetimi hizmetimize]] göz atın. Kendi hesabınızda, eğitmenle birlikte form reklamı kurmayı öğrenmek isterseniz bunu [[training|canlı Meta reklam eğitimimizde]] uyguluyoruz.</p>
""",
    "faq": [
      ("Meta form reklamı ile potansiyel müşteri reklamı aynı şey mi?", "Evet. Meta'da Potansiyel Müşteri hedefiyle açılan ve Facebook ya da İnstagram içinde anında form gösteren reklamlara genellikle form reklamı denir."),
      ("Form reklamı için web sitesi gerekir mi?", "Form, Facebook ve İnstagram içinde açıldığı için web sitesi şart değildir. Ancak Meta formda gizlilik politikası linki ister; bu metni yayınlayabileceğiniz bir sayfanız olmalıdır."),
      ("Form reklamından gelen bilgileri nereden indiririm?", "Meta Business Suite'teki Potansiyel Müşteri Merkezi'nden kayıtları görüp indirebilirsiniz. Kayıt sayısı fazlaysa CRM'inizi webhook ile bağlayarak kayıtları otomatik alabilirsiniz."),
      ("Formda kaç soru olmalı?", "Çoğu işletme için ad, telefon ve bir iki eleme sorusu yeterlidir. Soru sayısı arttıkça formu tamamlayan kişi sayısı düşer."),
      ("Form reklamı mı mesaj reklamı mı daha iyi?", "Telefonla geri dönüş yapan ve kayıtları liste hâlinde takip etmek isteyen işletmeler için form, gün içinde mesajlara hızlı cevap verebilen işletmeler için mesaj reklamı daha uygundur."),
      ("Örnek bir Meta anında formunda hangi sorular olmalı?", "Önceden dolu ad soyad ve telefon alanları, bir çoktan seçmeli eleme sorusu ve gerekiyorsa bir randevu sorusu çoğu işletme için yeterlidir. Buna gizlilik politikası linki ve ne zaman aranacağını söyleyen bir tamamlama ekranı eklenir."),
      ("Yayındaki bir Meta formunu silebilir miyim?", "Hayır, Meta formların silinmesini desteklemez; formu yalnızca arşivleyebilirsiniz. Arşivlenen form reklamda kullanılamaz ama gerekirse yeniden etkinleştirilebilir."),
    ],
  },
  "en": {
    "slug": "facebook-lead-ads-instant-forms",
    "title": "Facebook lead form ads: instant form setup + example",
    "desc": "How to set up Facebook lead form ads: a Meta instant form example, question types and fields, appointment questions, privacy policy and where to find leads.",
    "answer": "To run Facebook lead form ads, create a campaign with the Leads objective in Ads Manager, choose instant forms as the conversion location and keep the form short: name, phone and one or two qualifying questions, a privacy policy link and a thank-you screen. Download leads from the Leads Center in Meta Business Suite or connect your CRM, and call people back the same day.",
    "body": """
<p>Lead ads, also called instant forms, let people tap a button in your ad and fill in a short form inside Facebook or Instagram without leaving the app. If you don't have a website, your site is slow, or your team sells over the phone, this format works well. Here's how we set up lead ads, keep forms short but selective, and follow up on the leads that come in.</p>
<h2>What are Meta lead ads and how do they work?</h2>
<p>According to Meta's developer documentation, lead ads give people a quick and privacy-safe way to sign up for information from your business; the form is mobile-friendly and uses information people have already shared with Facebook (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). In practice, fields like name, email or phone are often prefilled, so people just check and submit. The same documentation notes that leads belong to your Facebook Page, and that an Instagram account is required if you want to run lead ads on Instagram.</p>
<h2>Lead ads or messaging ads?</h2>
<p>Both bring in enquiries, but they work differently:</p>
<table>
<thead><tr><th></th><th>Lead ads</th><th>Messaging ads</th></tr></thead>
<tbody>
<tr><td>What people do</td><td>Leave a name and phone number</td><td>Write on WhatsApp, Messenger or Instagram</td></tr>
<tr><td>Your job</td><td>Call them back</td><td>Reply fast</td></tr>
<tr><td>Strength</td><td>Leads collected in one list, easy to push to a CRM</td><td>Questions answered on the spot</td></tr>
<tr><td>Best for</td><td>Businesses that sell or book by phone</td><td>Teams that can reply during the day</td></tr>
</tbody>
</table>
<p>We use both for preschools, real estate and beauty businesses; the team's way of working decides. We compare them by sector in our [[post:anaokulu-rehber|guide to advertising a preschool to parents]] and in our [[post:emlak|real estate Facebook ads guide]]. If you go with messages, our [[post:whatsapp-reklami|click-to-WhatsApp ads setup guide]] walks through it step by step.</p>
<h2>How do you set up a Meta lead ad step by step?</h2>
<ol>
<li><strong>Pick the objective.</strong> In Ads Manager, create a campaign with the <strong>Leads</strong> objective and choose “Instant forms” as the conversion location at ad set level (<a href="https://www.facebook.com/business/help/761812391313386" target="_blank" rel="noopener">Meta Business Help Center</a>).</li>
<li><strong>Set the audience and location.</strong> If you're local, limit it to the area you serve. Forms are easy to submit, so an oversized audience means irrelevant leads.</li>
<li><strong>Choose the form type.</strong> Meta asks whether you want more volume or higher intent. Higher intent adds a review step where people confirm their details before submitting. If you'll follow up by phone, we usually pick this one.</li>
<li><strong>Write the intro screen.</strong> A short headline and a sentence on what happens next is enough, for example “Leave your details and we'll call you today to book a visit.”</li>
<li><strong>Keep questions few.</strong> Name and phone cover most businesses. Add only one or two qualifying questions such as “When do you want to start?” or “Which area are you in?”. Every extra question costs completions.</li>
<li><strong>Add your privacy policy and consent text.</strong> Meta asks for a link to your privacy policy when you create the form. If you collect personal data in Turkey, the disclosure duty in Article 10 of Personal Data Protection Law No. 6698 also applies (<a href="https://www.mevzuat.gov.tr/mevzuat?MevzuatNo=6698&MevzuatTur=1&MevzuatTertip=5" target="_blank" rel="noopener">Turkish legislation database</a>), so the linked page should include that notice. You can also add custom consent checkboxes; Meta stores the answers with each lead (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/retrieving.md" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Use the thank-you screen.</strong> Tell people when they'll be called, and add a WhatsApp or website button for those who want to reach you right away.</li>
<li><strong>Build the ad and publish.</strong> The image, copy and the form's intro screen should promise the same thing. Advertising a “free trial class” and then asking about something else is a classic reason people abandon the form.</li>
</ol>
<h2>What does a good Facebook instant form look like? An example</h2>
<p>The quickest way to answer “how should I build my form?” is a screen-by-screen example. Here's an instant form a preschool could use for its enrollment season; the copy is only illustrative, so adapt it to your own offer:</p>
<table>
<thead><tr><th>Form screen</th><th>Example content</th></tr></thead>
<tbody>
<tr><td>Intro</td><td>“2027 enrollment is open. Leave your details and we'll find a time for you to visit the school.”</td></tr>
<tr><td>Prefilled questions</td><td>Full name and phone number</td></tr>
<tr><td>Qualifying question (multiple choice)</td><td>“How old is your child?” 2–3 / 3–4 / 4–5</td></tr>
<tr><td>Appointment question</td><td>“Preferred day and time for a school visit”</td></tr>
<tr><td>Privacy</td><td>Link to a privacy policy that covers how you use the data</td></tr>
<tr><td>Completion screen</td><td>“Thanks! We'll call you today.” plus a WhatsApp button</td></tr>
</tbody>
</table>
<p>This keeps the form short enough to finish in under two minutes while giving you the two things you need before you call: the age group and a convenient time. The rest of the parent-targeting setup is in our guide to [[post:anaokulu|targeting the right parents with preschool ads]].</p>
<h2>Which lead form fields and question types can you use?</h2>
<p>These are the main question types described in Meta's developer documentation (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create" target="_blank" rel="noopener">Meta for Developers</a>):</p>
<ul>
<li><strong>Prefilled contact fields:</strong> full name (or first and last name), email and phone, filled in from information people have shared with Meta.</li>
<li><strong>Custom questions:</strong> questions you write yourself; add options and they appear as multiple choice. This is how we build qualifying questions.</li>
<li><strong>Appointment request:</strong> shows a date and time selector with a limited choice of hours, with an optional note such as “We'll call you to confirm your appointment.” Useful for salons, clinics and school visits.</li>
<li><strong>Store locator:</strong> lets people pick their nearest branch; it requires a store Pages structure on Facebook. We cover that setup for multi-location businesses in our [[post:magaza|Facebook ads for retail stores guide]].</li>
</ul>
<p>The same documentation says forms are optimized for lead volume by default, while the higher-intent setting adds a step where people review and confirm their answers before submitting. You can also add a file download button to the completion screen, which works well if you offer a brochure or price list in exchange for the form.</p>
<h2>Can you edit or delete an instant form after it's published?</h2>
<p>When we need to add a question or rewrite a live form, we don't edit the old one: we duplicate it, make a new version and attach that to the ad, so it stays clear which form brought in which leads. You can't delete the old form either. Meta doesn't support deleting lead forms, only archiving them; archived forms are hidden from the Forms Library by default and can't be used in ads, but you can reactivate them later (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/guides/lead-ads/create" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<h2>Where do you find your leads and how do you follow up?</h2>
<p>Meta offers three ways to get leads: manage and download them in the Leads Center in Meta Business Suite, connect your CRM with webhooks to receive them in near real time, or pull them in bulk through the Graph API (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). Webhook notifications can arrive with a delay of a few minutes. For a small business, checking the Leads Center at set times every day and turning it into a call list is the simplest approach; move to a CRM integration as volume grows.</p>
<p>Remember: lead ads are won on the phone, not in the form. We recommend calling within the first few hours and sending a short message the same day to anyone you can't reach.</p>
<h2>How do you improve lead quality?</h2>
<p>The most common complaint about lead ads is “lots of leads, nobody picks up”. Here's what we do about it:</p>
<ul>
<li><strong>Add a qualifying question:</strong> one multiple-choice question filters out casual sign-ups.</li>
<li><strong>Use the higher-intent form type:</strong> the review step cuts accidental submissions.</li>
<li><strong>Send outcomes back to Meta:</strong> Meta says that sharing CRM data about your leads (called, booked, converted) lets it optimize for lead quality (<a href="https://developers.facebook.com/docs/marketing-api/guides/lead-ads/" target="_blank" rel="noopener">Meta for Developers</a>). That data flows through the Conversions API, which we explain in [[post:donusum-api|Meta Conversions API vs Pixel]].</li>
<li><strong>Re-reach people who opened the form:</strong> you can build a custom audience of people who opened or submitted your form; see our [[post:yeniden-hedefleme|Facebook retargeting guide]].</li>
</ul>
<h2>What are the most common lead ad mistakes?</h2>
<ul>
<li>Asking six or seven questions, which drags down completions.</li>
<li>Linking the privacy policy field to your homepage or a generic page.</li>
<li>Downloading leads once a week, by which time people have forgotten you.</li>
<li>Judging only on cost per lead; what matters is how many leads become conversations and sales.</li>
</ul>
<h2>Want help setting up lead ads?</h2>
<p>If you'd like us to build the form flow, qualifying questions and CRM connection, see our [[services|Meta ads management service]]. If you'd rather learn to set up lead ads on your own account with an instructor, we do exactly that in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Are lead ads and instant forms the same thing?", "Yes. Ads created with the Leads objective that open a form inside Facebook or Instagram are usually called lead ads or instant form ads."),
      ("Do I need a website for Facebook lead ads?", "No, the form opens inside Facebook and Instagram. Meta does ask for a privacy policy link in the form, though, so you need a page where that policy is published."),
      ("Where do I download leads from Facebook lead ads?", "In the Leads Center in Meta Business Suite. If you get many leads, connect your CRM with webhooks to receive them automatically."),
      ("How many questions should a lead form have?", "For most businesses, name, phone and one or two qualifying questions are enough. Each extra question lowers the number of completed forms."),
      ("Are lead ads or messaging ads better?", "Lead ads suit businesses that follow up by phone and want leads in one list; messaging ads suit teams that can reply to messages quickly during the day."),
      ("What should a Meta instant form example include?", "For most businesses: prefilled full name and phone fields, one multiple-choice qualifying question and, if you book visits, an appointment question. Add a privacy policy link and a completion screen that says when you'll call."),
      ("Can I delete a Facebook lead form?", "No. Meta doesn't support deleting lead forms, only archiving them. An archived form can't be used in ads, but it can be reactivated later."),
    ],
  },
},
{
  "key": "reddedildi",
  "date": "2026-12-07",
  "updated": "2026-12-28",
  "minutes": 7,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["gosterilmiyor", "guzellik", "magaza"],
  "tr": {
    "slug": "meta-reklam-reddedildi",
    "title": "Meta reklamınız reddedildi mi? Sebepler ve ne yapmalı",
    "desc": "Facebook ve İnstagram reklamınız neden reddedildi, neden sürekli reddediliyor? Ret gerekçesini bulun, reklamı düzeltin, gerekirse yeniden inceleme isteyin.",
    "answer": "Meta reklamınız reddedildiyse önce Reklam Yöneticisi'nde reklamın yanındaki ve Hesap Kalitesi ekranındaki ret gerekçesini okuyun. Gerekçe haklıysa görseli, metni, hedeflemeyi ya da açılış sayfasını politikaya uygun hâle getirip reklamı düzenleyin; kararın hatalı olduğunu düşünüyorsanız aynı ekrandan yeniden inceleme isteyin. Reklam sebepsiz yere reddedilmiş gibi görünüyorsa sorun çoğu zaman gözden kaçan bir yerdedir: görselin üzerindeki yazı, açılış sayfası ya da hedefleme. Reddedilen reklamı aynen kopyalayıp yeniden yayınlamaya çalışmayın.",
    "body": """
<p>“Reklamınız reddedildi” bildirimi, özellikle kampanyayı tam açmak üzereyken geldiğinde moral bozar. Çoğu zaman sebep, metindeki tek bir cümle, görseldeki bir detay ya da açılış sayfasındaki bir eksikliktir ve düzeltilebilir. Bu yazıda ret gerekçesini nasıl okuduğumuzu, en sık karşılaştığımız ret sebeplerini ve yeniden inceleme isteğini ne zaman gönderdiğimizi anlatıyoruz. Reklamınız reddedilmemiş ama yine de gösterim almıyorsa [[post:gosterilmiyor|reklamın aktif ama gösterilmemesinin 7 sebebine]] bakın.</p>
<h2>Meta reklamları neden reddeder?</h2>
<p>Her reklam yayına girmeden önce Meta'nın inceleme sisteminden geçer. İnceleme yalnızca görseli kapsamaz; reklam metni, hedefleme ve reklamın yönlendirdiği açılış sayfası da değerlendirilir (<a href="https://www.facebook.com/business/help/204798856225114" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Bunlardan biri <a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>'na uymuyorsa reklam reddedilir ve hiç gösterilmez. Yani “görselim masum, neden reddedildi?” sorusunun cevabı çoğu zaman metinde ya da sitede saklıdır.</p>
<h2>Ret gerekçesini nerede görürsünüz?</h2>
<p>Reklam Yöneticisi'nde reddedilen reklamın Teslimat sütununda “Reddedildi” yazar; üzerine geldiğinizde ya da reklamı açtığınızda hangi politikaya takıldığı görünür. Aynı bilgiyi ve hesabınızdaki diğer kısıtlamaları Hesap Kalitesi ekranında topluca görebilirsiniz. Meta politika kararlarını nasıl uyguladığını ve itiraz yollarını ayrı bir sayfada açıklıyor (<a href="https://www.facebook.com/business/help/505720160452817" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</p>
<h2>Reklamım sebepsiz yere neden reddedildi?</h2>
<p>Bize gelen soruların önemli bir kısmı “Reklamımda hiçbir sorun yok, neden reddedildi?” sorusu. Deneyimimize göre bu durumda sebep neredeyse her zaman reklamın gözden kaçan bir parçasında çıkıyor. Meta yalnızca gördüğünüz görseli değil; metni, başlığı, hedeflemeyi ve açılış sayfasını da inceliyor. Sorunu bulmak için şu yerlere tek tek bakıyoruz:</p>
<ul>
<li><strong>Görselin üzerindeki yazı ve videonun içi:</strong> Görsel üzerine yazılmış bir slogan ya da videonun ortasındaki tek bir kare, ana metin kadar dikkate alınır.</li>
<li><strong>Başlık ve açıklama alanları:</strong> Ana metni düzelttiğiniz hâlde başlıkta ya da açıklamada aynı ifade kalmış olabilir. Birden fazla metin seçeneği girdiyseniz hepsini kontrol edin.</li>
<li><strong>Açılış sayfası:</strong> Reklam masum olsa bile yönlendirdiği sayfadaki bir ürün, iddia ya da çalışmayan bir link reddi tetikleyebilir.</li>
<li><strong>Hedefleme:</strong> Sektörünüzde yaş ya da özel reklam kategorisi kuralı varsa sorun reklamın içeriğinde değil, kitle ayarındadır.</li>
<li><strong>İndirim ve fiyat ifadeleri:</strong> “Garantili”, “en ucuz” ya da gerçekte uygulanmamış bir eski fiyat hem Meta'da hem mevzuat karşısında risklidir.</li>
</ul>
<p>Bunların hepsini kontrol ettiğiniz hâlde reklamın politikaya uyduğundan eminseniz karar hatalı olabilir; bu durumda reklamı değiştirmeden yeniden inceleme isteyin. Aşağıdaki tablo, en sık karşılaştığımız ret sebeplerini özetliyor.</p>
<h2>En sık gördüğümüz ret sebepleri nelerdir?</h2>
<table>
<thead><tr><th>Sebep</th><th>Örnek</th><th>Ne yapmalı?</th></tr></thead>
<tbody>
<tr><td>Kişisel özellik ima etmek</td><td>“Kilolarınızdan mı şikâyetçisiniz?”, “Borçlarınız mı var?”</td><td>Kişiye değil, hizmete odaklanan bir cümle kurun</td></tr>
<tr><td>Olumsuz öz algı yaratan görsel</td><td>Öncesi ve sonrası, kırışıklığa yakın çekim</td><td>Hizmeti, mekânı ya da süreci gösterin</td></tr>
<tr><td>Yaş kısıtlaması</td><td>Estetik işlem reklamında 18 yaş altını açık bırakmak</td><td>Yaş alt sınırını 18 yapın</td></tr>
<tr><td>Açılış sayfası sorunu</td><td>Çalışmayan link, reklamla ilgisiz sayfa</td><td>Linki ve sayfa içeriğini kontrol edin</td></tr>
<tr><td>Abartılı ya da yanıltıcı vaat</td><td>“Garantili sonuç”, gerçek olmayan indirim</td><td>Doğrulanabilir bilgi kullanın</td></tr>
</tbody>
</table>
<h3>1. Kişisel özellikleri ima eden metin</h3>
<p>Meta, reklamların kişinin sağlık durumu, maddi durumu, dini, cinsel yönelimi gibi kişisel özelliklerini doğrudan ya da dolaylı olarak ima etmesine izin vermiyor (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/" target="_blank" rel="noopener">Meta Reklam Standartları</a>). “Siz” diye başlayıp kişinin bir sorunu olduğunu varsayan sorular en sık ret sebeplerinden biridir. “Kilo vermek mi istiyorsunuz?” yerine “Kişiye özel beslenme danışmanlığı” gibi hizmeti anlatan bir ifade genellikle sorunu çözer.</p>
<h3>2. Sağlık ve görünümle ilgili görseller</h3>
<p>Sağlık ve görünümle ilgili ürün ve hizmetlerde Meta, olumsuz bir öz algı yaratmaya çalışan içerikleri kabul etmiyor; politika sayfasındaki uygun olmayan örnekler arasında kilo verme öncesi ve sonrası görselleri ve kırışıklığa yakından odaklanan görseller var (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Güzellik ve wellness işletmeleri için bu kuralları [[post:guzellik|güzellik salonu reklamı rehberimizde]] ayrıntılı anlattık.</p>
<h3>3. Yaş ve kategori kısıtlamaları</h3>
<p>Bazı sektörlerde hedefleme de kurala bağlıdır. Örneğin estetik işlemler, kilo verme ürün ve hizmetleri ile takviye reklamları yalnızca 18 yaş ve üzerine hedeflenebilir (<a href="https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Konut, iş ilanı ve kredi reklamları ise belirli bölgeleri hedeflediğinde Özel Reklam Kategorisi olarak beyan edilmelidir (<a href="https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category" target="_blank" rel="noopener">Meta for Developers</a>); yurt dışındaki alıcıya proje tanıtan emlakçılar için bunu [[post:emlak|emlak reklamı rehberimizde]] açıkladık.</p>
<h3>4. Açılış sayfası</h3>
<p>Link çalışmıyorsa, sayfa reklamda anlatılan ürünü içermiyorsa ya da sayfada politikaya aykırı bir içerik varsa reklam reddedilebilir. Reklamı göndermeden önce linki telefonda açıp sayfanın hızlı yüklendiğini ve reklamdaki teklifi gösterdiğini kontrol edin.</p>
<h3>5. Türkiye'deki reklam mevzuatı</h3>
<p>Meta'nın onayı, reklamın Türk mevzuatına uygun olduğu anlamına gelmez. Ticaret Bakanlığı, Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği'nde aldatıcı reklamlara karşı yapılan değişiklikleri duyurdu (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>). Kesin sonuç vaadi, gerçekte uygulanmamış bir “eski fiyat” ya da doğrulanamayan müşteri yorumu hem Meta'da hem mevzuat karşısında risk taşır. İndirim öncesi fiyatın nasıl gösterilmesi gerektiğini [[post:magaza|mağaza reklamlarında 2026 indirim kuralları]] başlığında anlattık.</p>
<h2>Reddedilen reklamda sorun adım adım nasıl giderilir?</h2>
<ol>
<li><strong>Gerekçeyi okuyun.</strong> Reklam Yöneticisi'nde reklamı açın ya da Hesap Kalitesi ekranına gidin; hangi politikaya takıldığını not edin.</li>
<li><strong>Politika sayfasını açın.</strong> Gerekçedeki politikayı Meta Reklam Standartları'nda bulun ve uygun ile uygun olmayan örneklere bakın.</li>
<li><strong>Sorunlu parçayı bulun.</strong> Görseli, metni, başlığı, hedeflemeyi ve açılış sayfasını tek tek bu politikaya göre kontrol edin.</li>
<li><strong>Reklamı düzenleyin.</strong> Sorunlu kısmı değiştirip kaydedin; düzenlenen reklam yeniden incelemeye girer.</li>
<li><strong>Karar hatalıysa yeniden inceleme isteyin.</strong> Reklamın politikaya uyduğundan eminseniz değiştirmeden Hesap Kalitesi'nden inceleme talebi gönderin.</li>
<li><strong>Bekleyin.</strong> İnceleme sürerken aynı reklamı tekrar tekrar düzenlemeyin ya da kopyasını açmayın.</li>
</ol>
<h2>Düzenlemek mi, yeniden inceleme istemek mi?</h2>
<p>Gerekçe makulse, yani metinde gerçekten kişiye yönelik bir soru ya da görselde öncesi ve sonrası karşılaştırması varsa, düzenlemek daha hızlıdır. Reklamın politikaya uyduğunu ve sistemin hata yaptığını düşünüyorsanız yeniden inceleme isteyin. Reddedilen reklamı küçük değişikliklerle defalarca yeniden yüklemek ise iyi bir fikir değildir; Meta'nın reklam standartları inceleme sistemini atlatmaya çalışan davranışları ayrıca yasaklar ve tekrarlayan ihlaller hesap düzeyinde kısıtlamaya yol açabilir. Bu noktaya geldiyseniz [[post:hesap-kisitlandi|Meta reklam hesabı kısıtlandığında itiraz adımlarına]] bakın.</p>
<h2>Öne Çıkar ile verilen reklam da reddedilir mi?</h2>
<p>Evet. Öne Çıkar ile verilen reklamlar da aynı incelemeden geçer. Fark şudur: Reklam Yöneticisi'nde gerekçeyi, Hesap Kalitesi'ni ve reklamın tüm parçalarını daha rahat görür ve düzenlersiniz. İki araç arasındaki farkı [[post:one-cikar|Öne Çıkar mı, Reklam Yöneticisi mi karşılaştırmamızda]] anlattık.</p>
<h2>Reklamlarım neden sürekli reddediliyor?</h2>
<p>Reklamlarınız sürekli reddediliyorsa sorun genellikle tek bir reklamda değil, bütün reklamlarınızda ortak olan bir parçadadır. Meta'nın inceleme sistemi büyük ölçüde otomasyonla çalışır; görsel, video, metin ve hedeflemenin yanında reklamın yönlendirdiği açılış sayfasına da bakar (<a href="https://www.facebook.com/business/ads/review-policy-guidelines" target="_blank" rel="noopener">Meta for Business: Reklam inceleme politikası</a>). Her reklamda aynı açılış sayfasını, aynı kalıp cümleyi ya da aynı görsel stilini kullanıyorsanız yeni açtığınız reklam da aynı sebeple takılır. Tekrarlayan retlerde biz şu sırayla ilerliyoruz:</p>
<ol>
<li><strong>Ret gerekçelerini yan yana koyun.</strong> Son reddedilen reklamların hangi politikaya takıldığını bir listeye yazın. Hep aynı politika çıkıyorsa sorun, reklamların ortak parçasındadır.</li>
<li><strong>Ortak açılış sayfasını kontrol edin.</strong> Bütün reklamlar aynı sayfaya gidiyorsa sorun sayfada olabilir: politikaya aykırı bir ürün, doğrulanamayan bir iddia ya da çalışmayan bir bölüm.</li>
<li><strong>Kalıp ifadeleri değiştirin.</strong> Her reklamda tekrar eden “Siz de bu sorunu mu yaşıyorsunuz?” gibi bir soru ya da “garantili” gibi bir kelime, her reklamın aynı sebeple reddedilmesine yol açabilir.</li>
<li><strong>Sektör ve kitle ayarlarını kontrol edin.</strong> Yaş sınırı ya da özel reklam kategorisi gerektiren bir sektördeyseniz eksik ayar, kopyaladığınız her yeni reklam setine taşınır.</li>
<li><strong>Hesap Kalitesi ekranına bakın.</strong> Meta, hatalı reddedildiğini düşündüğünüz reklamlar ve kısıtlanan hesaplar için Hesap Kalitesi'nden inceleme istenebileceğini belirtiyor (<a href="https://transparency.meta.com/policies/ad-standards/understanding-our-advertising-standards" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Sorun tek tek reklamlarda değil hesabın kendisindeyse önce onu çözün.</li>
<li><strong>Düzeltmeden yeniden yüklemeyin.</strong> Sorunlu parçayı bulmadan aynı reklamı küçük değişikliklerle tekrar tekrar göndermek, ret sayısını artırmaktan başka bir işe yaramaz.</li>
</ol>
<p>Bu sıralama önemli, çünkü Meta politikaları ağır ya da tekrar tekrar ihlal etmeyi ve inceleme sürecinden kaçmaya çalışmayı, bir işletmenin reklam vermesini kısıtlayabileceği sebepler arasında sayıyor (<a href="https://www.facebook.com/business/ads/review-policy-guidelines" target="_blank" rel="noopener">Meta for Business</a>). Yani tekrarlayan retler zamanla tek bir reklamı değil, reklam hesabınızı da etkileyebilir.</p>
<h2>Reklamlarınızı birlikte gözden geçirelim mi?</h2>
<p>Ortak sorunu bulmak bazen dışarıdan bir gözle daha kolaydır. Reklam metinlerinizi ve hesabınızı birlikte gözden geçirmek isterseniz [[services|Meta reklam yönetimi hizmetimizi]] inceleyebilirsiniz. Politikaları kendi hesabınızda, gerçek reklamlarınız üzerinden öğrenmek isterseniz bunu [[training|canlı Meta reklam eğitimimizde]] eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Meta reklamım neden reddedildi?", "En sık sebepler metnin kişisel bir özelliği ima etmesi, sağlık ve görünümle ilgili öncesi ve sonrası görseller, sektöre özel yaş kısıtlamalarına uyulmaması, çalışmayan ya da reklamla ilgisiz açılış sayfası ve abartılı vaatlerdir. Kesin gerekçe reklamın yanında ve Hesap Kalitesi ekranında yazar."),
      ("Reddedilen Facebook reklamı için nasıl itiraz edilir?", "Hesap Kalitesi ekranında reddedilen reklamı bulup yeniden inceleme isteyebilirsiniz. Bunu, reklamın politikaya uyduğundan ve kararın hatalı olduğundan eminseniz yapın; gerekçe haklıysa reklamı düzenlemek daha hızlıdır."),
      ("Reddedilen reklamı düzenlersem tekrar incelenir mi?", "Evet. Görsel, metin, hedefleme ya da link gibi bir değişiklik kaydedildiğinde reklam yeniden incelemeye girer. İnceleme sürerken reklamı tekrar tekrar düzenlemeyin."),
      ("Reklamım sebepsiz yere reddedildi, ne yapmalıyım?", "Önce görselin üzerindeki yazıyı, başlık ve açıklama alanlarını, açılış sayfasını ve hedeflemeyi ret gerekçesindeki politikaya göre tek tek kontrol edin; sorun çoğu zaman bu gözden kaçan parçalardadır. Hepsi politikaya uygunsa reklamı değiştirmeden yeniden inceleme isteyin."),
      ("Reklamlarım neden sürekli reddediliyor?", "Tekrarlayan retlerde sebep çoğu zaman bütün reklamlarda ortak olan bir parçadır: aynı açılış sayfası, aynı kalıp ifade, aynı görsel stili ya da sektöre özel bir hedefleme kuralı. Ret gerekçelerini yan yana koyup ortak parçayı bulun ve onu düzeltin."),
      ("Meta reklam incelemesi ne kadar sürer?", "Meta'ya göre reklam incelemesi genellikle 24 saat içinde tamamlanır. Reklam yayındayken de yeniden incelenebilir; hedefleme, görsel, metin ya da link gibi bir değişiklik yeni bir incelemeyi başlatabilir."),
      ("Reklam reddi hesabımı etkiler mi?", "Tek bir ret genellikle yalnızca o reklamı etkiler. Ancak politika ihlalleri tekrar ettiğinde Meta hesap düzeyinde kısıtlama uygulayabilir; bu yüzden reddedilen reklamı aynen kopyalayıp yeniden yüklemek yerine sorunu düzeltin."),
    ],
  },
  "en": {
    "slug": "facebook-ad-rejected",
    "title": "Facebook ad rejected for no reason? Causes and fixes",
    "desc": "Facebook ad rejected for no reason, or ads keep getting rejected? Find the cause, fix copy, image, targeting or landing page, and know when to ask for review.",
    "answer": "If your Meta ad was rejected, first read the reason shown next to the ad in Ads Manager and in Account Quality. If the reason is fair, bring the image, copy, targeting or landing page in line with the policy and edit the ad; if you believe the decision is wrong, request another review from the same screen. When an ad seems rejected for no reason, the cause is usually a part you overlooked: text on the image, the landing page or the targeting. Don't duplicate the rejected ad and try again unchanged.",
    "body": """
<p>An “Ad rejected” notification is frustrating, especially right before a launch. Most of the time the cause is one line of copy, one detail in the image or a gap on the landing page, and it can be fixed. Here's how we read a rejection, the reasons we see most often and when we request another review. If your ad wasn't rejected but still isn't getting impressions, see [[post:gosterilmiyor|7 reasons an active Meta ad isn't delivering]].</p>
<h2>Why does Meta reject ads?</h2>
<p>Every ad goes through Meta's review system before it runs. Review isn't limited to the image: the copy, the targeting and the landing page the ad sends people to are checked too (<a href="https://www.facebook.com/business/help/204798856225114" target="_blank" rel="noopener">Meta Business Help Center</a>). If any of them breaks the <a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a>, the ad is rejected and won't run. So when the image looks harmless, the answer is often in the copy or on the website.</p>
<h2>Where can you see the rejection reason?</h2>
<p>In Ads Manager, a rejected ad shows “Rejected” in the Delivery column; hover over it or open the ad to see which policy it hit. Account Quality shows the same information, along with any other restrictions on your account. Meta explains how it enforces ad policies and how appeals work on a separate page (<a href="https://www.facebook.com/business/help/505720160452817" target="_blank" rel="noopener">Meta Business Help Center</a>).</p>
<h2>Why was my Facebook ad rejected for no reason?</h2>
<p>“There's nothing wrong with my ad, so why was it rejected?” is one of the questions we hear most. In our experience, the cause almost always turns up in a part of the ad that's easy to overlook. Meta doesn't only review the image you see; it also checks the copy, headline, targeting and landing page. To troubleshoot rejected ads, we go through these one by one:</p>
<ul>
<li><strong>Text on the image and inside the video:</strong> a slogan written on the image, or a single frame in the middle of a video, counts as much as the primary text.</li>
<li><strong>Headline and description fields:</strong> you may have fixed the primary text while the same phrase is still in the headline or description. If you added several text options, check every one.</li>
<li><strong>The landing page:</strong> even if the ad itself is fine, a product, claim or broken link on the page it sends people to can trigger a rejection.</li>
<li><strong>Targeting:</strong> if your industry has age rules or a special ad category, the problem is in the audience settings, not the creative.</li>
<li><strong>Price and discount wording:</strong> “guaranteed”, “cheapest” or an “original price” you never charged is a risk with Meta and with regulators.</li>
</ul>
<p>If you've checked all of these and you're confident the ad complies, the decision may simply be wrong; in that case, request another review without changing the ad. The table below sums up the rejection reasons we see most often.</p>
<h2>What are the most common rejection reasons?</h2>
<table>
<thead><tr><th>Reason</th><th>Example</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>Implying personal attributes</td><td>“Struggling with your weight?”, “Drowning in debt?”</td><td>Write about the service, not about the person</td></tr>
<tr><td>Images that create negative self-perception</td><td>Before-and-after, close-ups of wrinkles</td><td>Show the service, the space or the process</td></tr>
<tr><td>Age restrictions</td><td>Leaving under-18s in a cosmetic procedure ad</td><td>Set the minimum age to 18</td></tr>
<tr><td>Landing page issues</td><td>Broken link, page unrelated to the ad</td><td>Check the link and the page content</td></tr>
<tr><td>Exaggerated or misleading claims</td><td>“Guaranteed results”, fake discounts</td><td>Use claims you can back up</td></tr>
</tbody>
</table>
<h3>1. Copy that implies personal attributes</h3>
<p>Meta doesn't allow ads to assert or imply personal attributes such as someone's health, financial status, religion or sexual orientation (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/privacy-violations-personal-attributes/" target="_blank" rel="noopener">Meta Advertising Standards</a>). Questions that start with “you” and assume the reader has a problem are among the most common triggers. Swapping “Want to lose weight?” for something like “Personalized nutrition coaching” usually fixes it.</p>
<h3>2. Health and appearance images</h3>
<p>For health and appearance products and services, Meta rejects content that tries to create negative self-perception; its non-compliant examples include before-and-after weight loss images and close-ups of wrinkles (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance" target="_blank" rel="noopener">Meta Advertising Standards</a>). We cover these rules for beauty and wellness businesses in our [[post:guzellik|beauty salon Facebook ads guide]].</p>
<h3>3. Age and category restrictions</h3>
<p>In some industries the targeting itself is regulated. Ads for cosmetic procedures, weight loss products and services and supplements must target people 18 or older (<a href="https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness" target="_blank" rel="noopener">Meta Advertising Standards</a>). Housing, employment and credit ads must be declared as a special ad category when they target certain regions (<a href="https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category" target="_blank" rel="noopener">Meta for Developers</a>); we explain what that means for agents marketing to overseas buyers in our [[post:emlak|real estate Facebook ads guide]].</p>
<h3>4. The landing page</h3>
<p>An ad can be rejected if the link is broken, the page doesn't feature what the ad promotes, or the page itself contains content that breaks policy. Before submitting, open the link on your phone and check that it loads quickly and shows the offer from the ad.</p>
<h3>5. Local advertising law</h3>
<p>Approval by Meta doesn't mean an ad complies with local law. In Turkey, for example, the Ministry of Trade has announced amendments to the Commercial Advertising and Unfair Commercial Practices Regulation aimed at misleading ads (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">Turkish Ministry of Trade</a>). Guaranteed results, an “original price” that was never charged or unverifiable reviews are a risk both with Meta and with regulators. We explain how reference prices must be shown in Turkey since August 2026 in our [[post:magaza|guide to Facebook ads for retail stores]].</p>
<h2>How do you troubleshoot and fix a rejected ad, step by step?</h2>
<ol>
<li><strong>Read the reason.</strong> Open the ad in Ads Manager or go to Account Quality and note which policy it hit.</li>
<li><strong>Open the policy page.</strong> Find that policy in the Meta Advertising Standards and look at the compliant and non-compliant examples.</li>
<li><strong>Find the problem.</strong> Check the image, copy, headline, targeting and landing page against that policy, one by one.</li>
<li><strong>Edit the ad.</strong> Change the problem part and save; the edited ad goes back into review.</li>
<li><strong>Request another review if the decision is wrong.</strong> If you're confident the ad complies, request a review from Account Quality without changing it.</li>
<li><strong>Wait.</strong> Don't keep editing the same ad or create copies while it's in review.</li>
</ol>
<h2>Should you edit the ad or request another review?</h2>
<p>If the reason makes sense, for example the copy really does address a personal attribute or the image is a before-and-after, editing is faster. If you believe the ad complies and the system got it wrong, request another review. Re-uploading a rejected ad over and over with small tweaks is a bad idea: Meta's standards separately prohibit trying to get around its review systems, and repeated violations can lead to account-level restrictions. If it has already come to that, see [[post:hesap-kisitlandi|what to do when your Facebook ad account is restricted]].</p>
<h2>Can boosted posts be rejected too?</h2>
<p>Yes. Boosted posts go through the same review. The difference is that Ads Manager makes it easier to see the reason, check Account Quality and edit every part of the ad. We compare the two in [[post:one-cikar|Boost post vs Ads Manager]].</p>
<h2>Why do my Facebook ads keep getting rejected?</h2>
<p>If your ads keep getting rejected, the problem is usually not one ad but something all of them share. Meta's review relies mainly on automation and looks at images, video, text and targeting, as well as the ad's destination, such as a landing page (<a href="https://www.facebook.com/business/ads/review-policy-guidelines" target="_blank" rel="noopener">Meta for Business: ad review policy</a>). If every ad uses the same landing page, the same stock phrase or the same visual style, each new ad will trip over the same thing. When rejections repeat, this is the order we work in:</p>
<ol>
<li><strong>Put the rejection reasons side by side.</strong> List which policy each recent rejected ad hit. If it's the same policy every time, look for the part those ads have in common.</li>
<li><strong>Check the shared landing page.</strong> If all your ads point to one page, the issue may be on that page: a restricted product, a claim you can't back up or a section that doesn't work.</li>
<li><strong>Replace recurring phrases.</strong> A question like “Are you struggling with this too?” or a word like “guaranteed” that appears in every ad can get every ad rejected for the same reason.</li>
<li><strong>Check industry and audience settings.</strong> If your industry needs a minimum age or a special ad category, a missing setting is copied into every new ad set you duplicate.</li>
<li><strong>Look at Account Quality.</strong> Meta says you can request a review in Account Quality if you think an ad was mistakenly rejected or your account was mistakenly restricted (<a href="https://transparency.meta.com/policies/ad-standards/understanding-our-advertising-standards" target="_blank" rel="noopener">Meta Advertising Standards</a>). If the restriction is on the account rather than individual ads, solve that first.</li>
<li><strong>Don't re-upload without a fix.</strong> Sending the same ad again and again with small tweaks, before you've found the problem, only adds to your rejection count.</li>
</ol>
<p>This matters because Meta lists severe or repeated policy violations, and attempts to evade its review process, among the reasons it may restrict a business from advertising (<a href="https://www.facebook.com/business/ads/review-policy-guidelines" target="_blank" rel="noopener">Meta for Business</a>). Over time, repeated rejections can affect your ad account, not just a single ad.</p>
<h2>Want us to review your ads with you?</h2>
<p>A shared problem is often easier to spot with a second pair of eyes. If you'd like us to review your ad copy and account with you, see our [[services|Meta ads management service]]. If you'd rather learn the policies on your own account with your real ads, we do that together in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Why was my Meta ad rejected?", "The most common reasons are copy that implies a personal attribute, before-and-after images for health or appearance, ignoring industry age restrictions, a broken or unrelated landing page and exaggerated claims. The exact reason is shown next to the ad and in Account Quality."),
      ("How do I appeal a rejected Facebook ad?", "Find the rejected ad in Account Quality and request another review. Do this when you're confident the ad complies and the decision was wrong; if the reason is fair, editing the ad is faster."),
      ("If I edit a rejected ad, is it reviewed again?", "Yes. Saving a change to the image, copy, targeting or link sends the ad back into review. Avoid editing it repeatedly while it's in review."),
      ("Why was my Facebook ad rejected for no reason?", "Usually the reason is in a part that's easy to miss: text on the image, the headline or description fields, the landing page or the targeting. Check each against the policy named in the rejection; if everything complies, request another review without changing the ad."),
      ("Why do my Facebook ads keep getting rejected?", "When rejections repeat, the cause is usually something all your ads share: the same landing page, the same phrase, the same visual style or an industry targeting rule. Put the rejection reasons side by side, find the common part and fix it."),
      ("How long does Meta ad review take?", "According to Meta, ad review is typically completed within 24 hours. Ads can also be reviewed again while they're live, and changes to targeting, images, text or links can trigger a new review."),
      ("Can an ad rejection affect my account?", "A single rejection usually affects only that ad. But Meta can restrict an account when policy violations repeat, so fix the problem instead of re-uploading the same ad."),
    ],
  },
},
{
  "key": "katalog",
  "date": "2026-12-06",
  "updated": "2026-12-21",
  "minutes": 9,
  "cat": ("E-Ticaret", "E-Commerce"),
  "related": ["yeniden-hedefleme", "donusum-api", "gosterilmiyor"],
  "tr": {
    "slug": "meta-katalog-reklami-nasil-yapilir",
    "title": "Meta katalog reklamları nasıl yapılır? Kurulum ve örnek",
    "desc": "Meta katalog reklamları nasıl kurulur? Ürün veri akışı, piksel eşleşmesi ve Advantage+ kampanya adımları; tek ürün üzerinden örnek ve sık yapılan hatalar.",
    "answer": "Meta katalog reklamları için önce Ticaret Yöneticisi'nde ürünlerinizi bir kataloğa yüklersiniz, sonra Meta Pikselini ürün görüntüleme, sepete ekleme ve satın alma etkinliklerini katalogdaki ürün kimlikleriyle gönderecek şekilde kurarsınız. Ardından Reklam Yöneticisi'nde Satışlar hedefli bir kampanyada kataloğu seçip Advantage+ katalog reklamı oluşturursunuz; Meta her kişiye ilgilenebileceği ürünleri otomatik gösterir.",
    "body": """
<p>Yüzlerce ürünü olan bir e-ticaret sitesi için her ürüne ayrı reklam hazırlamak mümkün değildir. Meta'nın katalog reklamları (eski adıyla dinamik reklamlar, bugünkü adıyla Advantage+ katalog reklamları) bu sorunu çözer: ürünlerinizi bir kez kataloğa yüklersiniz, Meta da her kişiye ilgilenebileceği ürünleri görseli, adı ve fiyatıyla otomatik gösterir. Bu yazıda katalog reklamını nasıl kurduğumuzu, hangi parçaların birbirine bağlı olduğunu ve en sık gördüğümüz hataları anlatıyoruz.</p>
<h2>Meta katalog reklamı nedir?</h2>
<p>Katalog reklamı, tek bir reklam şablonundan katalogdaki ürünlere göre çoğalan bir reklamdır. Siz başlık, metin ve format belirlersiniz; görsel, ürün adı ve fiyat katalogdan gelir. Meta bu reklamları sitenizde ürün görüntüleyen ya da sepete ekleyen kişilere tekrar gösterebildiği gibi, sizi hiç tanımayan ama ürünlerinizle ilgilenme ihtimali olan geniş kitlelere de gösterebilir (<a href="https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads" target="_blank" rel="noopener">Meta for Developers, Advantage+ katalog reklamları</a>).</p>
<p>Klasik bir reklamla farkı şöyle özetlenebilir:</p>
<table>
<thead><tr><th></th><th>Klasik reklam</th><th>Katalog reklamı</th></tr></thead>
<tbody>
<tr><td>Görsel ve fiyat</td><td>Siz elle girersiniz</td><td>Katalogdan otomatik gelir</td></tr>
<tr><td>Ürün sayısı</td><td>Reklam başına bir veya birkaç ürün</td><td>Kataloğun tamamı ya da seçtiğiniz ürün grubu</td></tr>
<tr><td>Fiyat veya stok değişince</td><td>Reklamı düzenlemeniz gerekir</td><td>Katalog güncellenince reklam da güncellenir</td></tr>
<tr><td>Ön koşul</td><td>Reklam hesabı</td><td>Katalog + piksel etkinlikleri + ürün kimliği eşleşmesi</td></tr>
</tbody>
</table>
<h2>Katalog reklamı için neye ihtiyacınız var?</h2>
<ul>
<li><strong>Bir ürün kataloğu:</strong> Meta Ticaret Yöneticisi'nde (Commerce Manager) oluşturulur.</li>
<li><strong>Meta Pikseli:</strong> Sitenizde kurulu olmalı ve kataloğa bağlanmalıdır.</li>
<li><strong>Doğru etkinlikler:</strong> Ürün görüntüleme (ViewContent), sepete ekleme (AddToCart) ve satın alma (Purchase) etkinlikleri, katalogdaki ürün kimliğini <code>content_ids</code> parametresiyle göndermelidir (<a href="https://developers.facebook.com/docs/meta-pixel/get-started/advantage-catalog-ads" target="_blank" rel="noopener">Meta for Developers, Advantage+ katalog reklamları için Meta Pikseli</a>).</li>
<li><strong>Reklam Yöneticisi:</strong> Katalog reklamı “Öne Çıkar” butonuyla verilemez. Farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</li>
</ul>
<h2>Meta katalog reklamı adım adım nasıl yapılır?</h2>
<ol>
<li><strong>Kataloğu oluşturun.</strong> Ticaret Yöneticisi'nde yeni bir katalog açın ve katalog türü olarak e-ticaret seçin. Katalog, reklam hesabınızın bağlı olduğu işletme portföyünde olmalıdır.</li>
<li><strong>Ürünleri yükleyin.</strong> Az ürününüz varsa elle ekleyebilirsiniz. Ürün sayısı fazlaysa ve sık değişiyorsa düzenli aralıklarla çekilen bir veri akışı (feed) ya da e-ticaret altyapınızın Meta entegrasyonu daha sağlıklıdır; stok ve fiyat böylece kendiliğinden güncellenir.</li>
<li><strong>Zorunlu alanları eksiksiz doldurun.</strong> Her ürün için kimlik (id), başlık, açıklama, stok durumu, ürün durumu, fiyat, ürün sayfası linki, görsel linki ve marka gibi alanlar gerekir; alanların tam listesi Meta'nın katalog alanları dokümanında yer alır (<a href="https://developers.facebook.com/docs/commerce-platform/catalog/fields/" target="_blank" rel="noopener">Meta for Developers, katalog alanları</a>).</li>
<li><strong>Pikseli kataloğa bağlayın.</strong> Ticaret Yöneticisi'nde kataloğun etkinlik kaynağı olarak pikselinizi seçin. Ardından Olaylar Yöneticisi'nde ViewContent, AddToCart ve Purchase etkinliklerinin geldiğini ve <code>content_ids</code> değerlerinin katalogdaki id'lerle aynı olduğunu kontrol edin. Tarayıcı kaynaklı kayıpları azaltmak için [[post:donusum-api|Meta Dönüşüm API kurulumunu]] da öneriyoruz.</li>
<li><strong>Ürün grupları oluşturun.</strong> Tüm kataloğu tek seferde reklama vermek yerine kategori, marka ya da fiyat aralığına göre ürün grupları kurun. Stokta olmayan ürünleri dışarıda bırakan bir filtre ekleyin.</li>
<li><strong>Kampanyayı kurun.</strong> Reklam Yöneticisi'nde Satışlar hedefli bir kampanya açın, kampanya ayarlarında kataloğu etkinleştirin ve ürün grubunu seçin.</li>
<li><strong>Kitleyi seçin.</strong> Ürünlerinizi görüntüleyen veya sepete ekleyen kişilere yeniden ulaşmak ya da ürünlerinizle ilgilenebilecek geniş bir kitleye göstermek arasında seçim yapın. Bu iki kullanımı ayrı reklam setlerinde izlemek, hangisinin sonuç getirdiğini görmeyi kolaylaştırır.</li>
<li><strong>Reklam şablonunu hazırlayın.</strong> Karusel ya da koleksiyon gibi bir format seçin; başlık ve açıklamada ürün adı, fiyat gibi katalog alanlarını kullanın. Kargo, iade ya da ödeme kolaylığı gibi bilgileri metne ekleyin.</li>
</ol>
<h2>Ürün veri akışı (feed) nasıl hazırlanır?</h2>
<p>Veri akışı, her satırı bir ürün olan bir tablodur. Meta CSV, TSV, RSS XML ve ATOM XML dosyalarının yanında Google E-Tablolar'ı da kabul eder; akış saatlik, günlük ya da haftalık çekilecek şekilde planlanabilir (<a href="https://developers.facebook.com/documentation/ads-commerce/catalog/overview" target="_blank" rel="noopener">Meta for Developers, kataloğa genel bakış</a>). En çok sorun çıkaran alanların kuralları şöyle (<a href="https://developers.facebook.com/docs/commerce-platform/catalog/fields/" target="_blank" rel="noopener">katalog alanları</a>):</p>
<ul>
<li><strong>id:</strong> En fazla 100 karakter. Mümkünse stok kodunuzu (SKU) kullanın. Aynı id katalogda yalnızca bir kez geçmelidir.</li>
<li><strong>title:</strong> Üst sınır 200 karakter; Meta, başlığın kesilmemesi için en fazla 65 karakter önerir.</li>
<li><strong>price:</strong> Sayı, boşluk ve üç harfli para birimi kodu: <code>899.90 TRY</code>. Ondalık ayırıcı virgül değil noktadır; ₺ simgesi kullanılmaz.</li>
<li><strong>image_link:</strong> JPEG ya da PNG, en az 500 x 500 piksel, en fazla 8 MB. Görseli değiştirdiğinizde yeni görselin adresi de farklı olmalıdır.</li>
<li><strong>item_group_id:</strong> Aynı ürünün renk ve beden seçenekleri tek bir grup kimliği altında toplanır.</li>
</ul>
<h2>Katalog reklamı örneği: tek bir ürün reklama nasıl dönüşür?</h2>
<p>Parçaların nasıl birleştiğini görmek için örnek bir ürün düşünelim. Aşağıdaki mağaza ve ürün hayalîdir, yalnızca yapıyı göstermek içindir.</p>
<table>
<thead><tr><th>Nerede?</th><th>Ne yazar?</th></tr></thead>
<tbody>
<tr><td>Katalogdaki id</td><td><code>KZK-201</code></td></tr>
<tr><td>Katalogdaki başlık</td><td>Yün karışımlı triko kazak, bej</td></tr>
<tr><td>Katalogdaki fiyat</td><td><code>899.90 TRY</code></td></tr>
<tr><td>Pikselin gönderdiği <code>content_ids</code></td><td><code>['KZK-201']</code></td></tr>
<tr><td>Reklam şablonundaki başlık</td><td><code>{{product.name}}</code></td></tr>
<tr><td>Kişinin gördüğü başlık</td><td>Yün karışımlı triko kazak, bej</td></tr>
</tbody>
</table>
<p>Bir ziyaretçi bu kazağın sayfasını açtığında piksel <code>KZK-201</code> kimliğini gönderir. Meta aynı kimliği katalogda bulur ve şablondaki <code>{{product.name}}</code> alanını o ürünün adıyla doldurur. Fiyat için <code>{{product.price}}</code>, indirimli fiyat girdiyseniz <code>{{product.current_price}}</code> alanı vardır (<a href="https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads/get-started" target="_blank" rel="noopener">Meta for Developers, katalog reklamlarına başlangıç</a>). Piksel <code>201</code>, katalog <code>KZK-201</code> derse zincir kopar; Meta iki kimliğin birebir aynı olmasını şart koşar (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-catalog-ads/faq" target="_blank" rel="noopener">Advantage+ katalog reklamları SSS</a>).</p>
<h2>Katalog reklamıyla yeniden hedefleme arasındaki fark nedir?</h2>
<p>Yeniden hedefleme bir kitle stratejisidir; katalog reklamı ise bir reklam türüdür. İkisi sık sık birlikte kullanılır: sepete ekleyip satın almayan kişiye, baktığı ürünü katalogdan otomatik çeken bir reklam gösterilir. Ama yeniden hedefleme katalog olmadan da yapılabilir; İnstagram etkileşimi ya da müşteri listesi gibi kaynaklarla nasıl kurulduğunu [[post:yeniden-hedefleme|Meta'da yeniden hedefleme rehberimizde]] anlattık.</p>
<h2>Katalog reklamı neden çalışmıyor? Sık gördüğümüz hatalar</h2>
<ul>
<li><strong>Ürün kimlikleri eşleşmiyor:</strong> Pikselin gönderdiği <code>content_ids</code> ile katalogdaki id farklıysa Meta kişinin baktığı ürünü bulamaz. Ticaret Yöneticisi'ndeki etkinlik eşleşmesi ekranı bu sorunu gösterir.</li>
<li><strong>Ürünler reddedilmiş:</strong> Katalogdaki ürünler de Meta'nın politikalarına göre incelenir; reddedilen ürün reklamda gösterilmez. Gerekçeyi okuma ve itiraz sırası [[post:reddedildi|reddedilen Meta reklamlarıyla]] benzerdir. Ticaret Yöneticisi'ndeki sorunlar bölümünü düzenli kontrol edin.</li>
<li><strong>Fiyat ve stok güncel değil:</strong> Sitede tükenen ürün reklamda görünmeye devam ederse hem bütçe boşa gider hem de müşteri kötü bir deneyim yaşar. Veri akışının güncellenme sıklığını kontrol edin.</li>
<li><strong>Görseller uygun değil:</strong> Bulanık, üzerine yoğun yazı basılmış ya da farklı oranlarda görseller karusel ve koleksiyon formatında kötü görünür.</li>
<li><strong>Reklam hiç gösterilmiyor:</strong> Bu durumda sorun çoğu zaman katalogda değil, bütçe, inceleme ya da kitle tarafındadır; [[post:gosterilmiyor|reklamın aktif ama gösterilmemesinin 7 sebebini]] kontrol edin.</li>
</ul>
<h2>Katalog reklamının başarısını nasıl ölçersiniz?</h2>
<p>Katalog reklamında temel ölçü satın alma ve reklam harcamasının getirisidir (ROAS). Bu değerlerin anlamlı olması için Purchase etkinliğinin sipariş tutarını ve para birimini doğru göndermesi gerekir. Raporlarda reklam düzeyinin yanında ürün düzeyindeki dökümlere de bakın; bazı ürünler bütçenin büyük kısmını harcayıp az satış getiriyorsa onları ayrı bir ürün grubuna alıp ayrı bütçeyle yönetebilirsiniz.</p>
<h2>Katalog reklamı kurulumunda nasıl destek alabilirsiniz?</h2>
<p>Katalog, piksel, Dönüşüm API ve ROAS takibini reklam yönetimiyle birlikte ele aldığımız [[services|e-ticaret büyüme hizmetimize]] göz atabilirsiniz. Kurulumu kendi hesabınızda adım adım öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] eğitmenle birlikte çalışıyoruz.</p>
""",
    "faq": [
      ("Meta katalog reklamı için web sitesi şart mı?", "Ürünlerinizin satın alınabileceği ya da incelenebileceği bir ürün sayfası olmalıdır; katalogdaki her ürün için bir link alanı istenir. Ziyaretçilere baktıkları ürünü yeniden göstermek için de sitenizde Meta Pikselinin kurulu olması gerekir."),
      ("Dinamik reklam ile Advantage+ katalog reklamı aynı şey mi?", "Evet. Meta, eskiden dinamik reklam olarak bilinen ürünün adını Advantage+ katalog reklamları olarak değiştirdi. Çalışma mantığı aynıdır: reklam içeriği katalogdan otomatik olarak gelir."),
      ("Katalog reklamında ürün fiyatları otomatik güncellenir mi?", "Katalog güncellendiğinde reklamdaki fiyat ve stok bilgisi de güncellenir. Bunun için ürünleri elle değil, düzenli çekilen bir veri akışı ya da e-ticaret altyapınızın Meta entegrasyonuyla yüklemenizi öneriyoruz."),
      ("Katalog reklamı Öne Çıkar ile verilebilir mi?", "Hayır. Katalog seçmek, ürün grubu belirlemek ve kitle ayarlamak için Meta Reklam Yöneticisi'nde Satışlar hedefli bir kampanya kurmanız gerekir."),
      ("Katalog reklamım neden ürün göstermiyor?", "En sık sebepler piksel etkinliklerindeki ürün kimliklerinin katalogla eşleşmemesi, ürünlerin politika incelemesinde reddedilmesi ve ürün grubunun boş kalmasıdır. Ticaret Yöneticisi'ndeki etkinlik eşleşmesi ve sorunlar ekranları bu durumları gösterir."),
      ("Ürün veri akışı ne sıklıkla güncellenmeli?", "Stok ve fiyat ne kadar sık değişiyorsa o kadar sık. Planlı veri akışları en fazla saatte bir çekilebilir; günlük çekim çoğu küçük mağaza için iyi bir başlangıçtır. Gün içinde ürün tükeniyorsa saatlik çekime geçin."),
      ("Katalog reklamı için en az kaç kişilik kitle gerekir?", "Meta'nın geliştirici dokümanına göre 20 kişiden küçük kitlelere reklam gösterilmez. Site trafiğiniz azsa yalnızca ürün görüntüleyenleri hedeflemek yerine geniş kitleyle başlamak daha gerçekçidir."),
    ],
  },
  "en": {
    "slug": "meta-catalog-ads-setup",
    "title": "Meta catalog ads: setup, product feed and an example",
    "desc": "Set up Meta catalog ads step by step: build the product feed, match Pixel IDs, launch an Advantage+ campaign, and follow one example product from feed to ad.",
    "answer": "To run Meta catalog ads, first upload your products to a catalog in Commerce Manager, then set up the Meta Pixel so ViewContent, AddToCart and Purchase events send the same product IDs as your catalog. Then create a Sales campaign in Ads Manager, turn on the catalog and build an Advantage+ catalog ad; Meta automatically shows each person the products they're most likely to care about.",
    "body": """
<p>If your store has hundreds of products, building a separate ad for each one isn't realistic. Meta's catalog ads, once called dynamic ads and now Advantage+ catalog ads, solve that: you upload your products to a catalog once, and Meta shows each person relevant products with their image, name and price. Below is how we set catalog ads up, which pieces depend on each other, and the mistakes we see most often.</p>
<h2>What are Meta catalog ads?</h2>
<p>A catalog ad is one template that multiplies across the products in your catalog. You set the headline, copy and format; the image, product name and price come from the catalog. Meta can show these ads to people who viewed or added products to cart on your site, and also to broad audiences who have never heard of you but are likely to be interested in what you sell (<a href="https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads" target="_blank" rel="noopener">Meta for Developers, Advantage+ catalog ads</a>).</p>
<p>Here's how they compare with a standard ad:</p>
<table>
<thead><tr><th></th><th>Standard ad</th><th>Catalog ad</th></tr></thead>
<tbody>
<tr><td>Image and price</td><td>Entered by hand</td><td>Pulled from the catalog</td></tr>
<tr><td>Number of products</td><td>One or a few per ad</td><td>The whole catalog or a product set</td></tr>
<tr><td>When price or stock changes</td><td>You edit the ad</td><td>The ad updates with the catalog</td></tr>
<tr><td>Prerequisites</td><td>An ad account</td><td>Catalog + Pixel events + matching product IDs</td></tr>
</tbody>
</table>
<h2>What do you need for catalog ads?</h2>
<ul>
<li><strong>A product catalog</strong>, created in Meta Commerce Manager.</li>
<li><strong>The Meta Pixel</strong> installed on your site and connected to the catalog.</li>
<li><strong>The right events:</strong> ViewContent, AddToCart and Purchase must send the catalog's product ID in the <code>content_ids</code> parameter (<a href="https://developers.facebook.com/docs/meta-pixel/get-started/advantage-catalog-ads" target="_blank" rel="noopener">Meta for Developers, Meta Pixel for Advantage+ catalog ads</a>).</li>
<li><strong>Ads Manager:</strong> catalog ads can't be run with the Boost button. We cover the difference in our [[post:one-cikar|Boost vs Ads Manager comparison]].</li>
</ul>
<h2>How do you set up Meta catalog ads, step by step?</h2>
<ol>
<li><strong>Create the catalog.</strong> In Commerce Manager, create a new catalog and choose e-commerce as the type. It should sit in the same business portfolio as your ad account.</li>
<li><strong>Add your products.</strong> A handful of products can be added manually. If you have many products that change often, use a scheduled data feed or your e-commerce platform's Meta integration so stock and prices update on their own.</li>
<li><strong>Fill in the required fields.</strong> Each product needs fields such as id, title, description, availability, condition, price, link, image link and brand; the full list is in Meta's catalog fields reference (<a href="https://developers.facebook.com/docs/commerce-platform/catalog/fields/" target="_blank" rel="noopener">Meta for Developers, catalog fields</a>).</li>
<li><strong>Connect the Pixel to the catalog.</strong> In Commerce Manager, add your Pixel as the catalog's event source. Then check in Events Manager that ViewContent, AddToCart and Purchase are firing and that their <code>content_ids</code> match the catalog IDs. To reduce browser-side data loss, we also recommend [[post:donusum-api|setting up the Meta Conversions API]].</li>
<li><strong>Build product sets.</strong> Rather than advertising the whole catalog at once, group products by category, brand or price range, and add a filter that leaves out-of-stock items out.</li>
<li><strong>Create the campaign.</strong> In Ads Manager, start a Sales campaign, turn on the catalog in the campaign settings and choose the product set.</li>
<li><strong>Choose the audience.</strong> Decide between reaching people who viewed or added your products to cart, and showing products to a broad audience likely to be interested. Running these as separate ad sets makes it easier to see which one delivers.</li>
<li><strong>Build the template.</strong> Pick a format such as carousel or collection, and use catalog fields like product name and price in the headline and description. Add shipping, returns or payment details to the copy.</li>
</ol>
<h2>How do you prepare a product feed for Meta ads?</h2>
<p>A product feed is a table with one product per row. Meta accepts CSV, TSV, RSS XML and ATOM XML files as well as Google Sheets, and you can schedule it to be fetched hourly, daily or weekly (<a href="https://developers.facebook.com/documentation/ads-commerce/catalog/overview" target="_blank" rel="noopener">Meta for Developers, catalog overview</a>). These are the fields that cause the most trouble, with Meta's rules for each (<a href="https://developers.facebook.com/docs/commerce-platform/catalog/fields/" target="_blank" rel="noopener">catalog fields</a>):</p>
<ul>
<li><strong>id:</strong> up to 100 characters. Use your SKU if you can. Each ID may appear only once in the catalog.</li>
<li><strong>title:</strong> the limit is 200 characters, but Meta recommends 65 at most so titles don't get cut off.</li>
<li><strong>price:</strong> a number, a space, then the three-letter currency code, such as <code>49.90 USD</code>. Use a period for decimals and leave out currency symbols.</li>
<li><strong>image_link:</strong> JPEG or PNG, at least 500 x 500 pixels and up to 8 MB. If you change an image, the new one needs a different URL.</li>
<li><strong>item_group_id:</strong> the same group ID ties together the colors and sizes of one product.</li>
</ul>
<h2>Meta catalog ads example: how does one product become an ad?</h2>
<p>Here's how the pieces fit together for a single product. The store and the product are made up, purely to show the structure.</p>
<table>
<thead><tr><th>Where</th><th>What it says</th></tr></thead>
<tbody>
<tr><td>ID in the catalog</td><td><code>KNT-201</code></td></tr>
<tr><td>Title in the catalog</td><td>Wool-blend sweater, beige</td></tr>
<tr><td>Price in the catalog</td><td><code>49.90 USD</code></td></tr>
<tr><td><code>content_ids</code> sent by the Pixel</td><td><code>['KNT-201']</code></td></tr>
<tr><td>Headline in the ad template</td><td><code>{{product.name}}</code></td></tr>
<tr><td>Headline the shopper sees</td><td>Wool-blend sweater, beige</td></tr>
</tbody>
</table>
<p>When a visitor opens the sweater's page, the Pixel sends <code>KNT-201</code>. Meta finds the same ID in the catalog and fills <code>{{product.name}}</code> with that product's title. For the price there's <code>{{product.price}}</code>, or <code>{{product.current_price}}</code> if you've set a sale price (<a href="https://developers.facebook.com/docs/marketing-api/advantage-catalog-ads/get-started" target="_blank" rel="noopener">Meta for Developers, get started with catalog ads</a>). If the Pixel says <code>201</code> and the catalog says <code>KNT-201</code>, the chain breaks: Meta requires the two IDs to match exactly (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/advantage-catalog-ads/faq" target="_blank" rel="noopener">Advantage+ catalog ads FAQ</a>).</p>
<h2>How are catalog ads different from retargeting?</h2>
<p>Retargeting is an audience strategy; a catalog ad is an ad type. They're often used together: someone who added to cart but didn't buy sees an ad that pulls the exact product from the catalog. But you can retarget without a catalog, using Instagram engagement or a customer list, as we explain in our [[post:yeniden-hedefleme|guide to Facebook retargeting ads]].</p>
<h2>Why aren't my catalog ads working? Common mistakes</h2>
<ul>
<li><strong>Product IDs don't match:</strong> if the <code>content_ids</code> sent by the Pixel differ from the catalog IDs, Meta can't find the product someone viewed. Commerce Manager's event matching view shows this.</li>
<li><strong>Products are rejected:</strong> catalog items are reviewed against Meta's policies too, and rejected items won't appear in ads. The way you read the reason and ask for another review is similar to [[post:reddedildi|fixing a rejected Facebook ad]]. Check the issues section in Commerce Manager regularly.</li>
<li><strong>Price and stock are stale:</strong> if an item that's sold out on your site keeps showing in ads, you waste budget and frustrate shoppers. Check how often your feed refreshes.</li>
<li><strong>The images don't fit:</strong> blurry images, heavy text overlays or mixed aspect ratios look poor in carousel and collection formats.</li>
<li><strong>The ad doesn't deliver at all:</strong> that's usually a budget, review or audience issue rather than a catalog one; work through [[post:gosterilmiyor|7 reasons an active ad isn't delivering]].</li>
</ul>
<h2>How do you measure catalog ad performance?</h2>
<p>The core metrics are purchases and return on ad spend (ROAS). For those numbers to mean anything, the Purchase event has to send the order value and currency correctly. Look at product-level breakdowns as well as ad-level results; if a few products eat most of the budget without selling, move them into their own product set with a separate budget.</p>
<h2>How can we help with catalog ads?</h2>
<p>Our [[services|e-commerce growth service]] handles catalog, Pixel, Conversions API and ROAS tracking alongside ad management. If you'd rather learn the setup on your own account, we work through it with you in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Do I need a website for Meta catalog ads?", "You need a product page where each item can be viewed or bought, since every catalog item needs a link. To show visitors the products they viewed, the Meta Pixel also has to be installed on your site."),
      ("Are dynamic ads and Advantage+ catalog ads the same thing?", "Yes. Meta renamed what used to be called dynamic ads to Advantage+ catalog ads. They work the same way: ad content is pulled automatically from your catalog."),
      ("Do prices in catalog ads update automatically?", "When the catalog updates, price and stock in the ad update too. That's why we recommend a scheduled data feed or your platform's Meta integration instead of adding products by hand."),
      ("Can I run catalog ads with the Boost button?", "No. Choosing a catalog, a product set and an audience requires a Sales campaign in Meta Ads Manager."),
      ("Why aren't my catalog ads showing products?", "The most common causes are Pixel product IDs that don't match the catalog, items rejected in policy review and an empty product set. Commerce Manager's event matching and issues views show these problems."),
      ("How often should a Meta product feed update?", "As often as your stock and prices change. Scheduled feeds can be fetched once an hour at most. Daily is a sensible start for most small stores; switch to hourly if items sell out during the day."),
      ("How big does the audience need to be for catalog ads?", "Meta's developer documentation says ads don't deliver to audiences of fewer than 20 people. If your site has little traffic, starting with a broad audience is more realistic than targeting only product viewers."),
    ],
  },
},
{
  "key": "yeniden-hedefleme",
  "date": "2026-12-05",
  "updated": "2026-12-25",
  "minutes": 9,
  "cat": ("E-Ticaret", "E-Commerce"),
  "related": ["donusum-api", "one-cikar", "mesaj-gelmiyor"],
  "tr": {
    "slug": "meta-yeniden-hedefleme-nasil-yapilir",
    "title": "Meta'da yeniden hedefleme (retargeting) nasıl yapılır?",
    "desc": "Facebook ve İnstagram'da yeniden hedefleme nasıl yapılır? Site ziyaretçisi, etkileşim ve müşteri listesi özel hedef kitleleri, süreler ve adım adım kurulum.",
    "answer": "Meta'da yeniden hedefleme, sitenizi ziyaret eden, İnstagram veya Facebook hesabınızla etkileşime giren ya da müşteri listenizde olan kişilerden özel hedef kitle oluşturup onlara ayrı bir reklam göstermektir. Reklam Yöneticisi'nde Hedef Kitleler bölümünden özel hedef kitle oluşturulur; site ziyaretçisi kitleleri için sitenizde Meta Pikseli kurulu olmalıdır.",
    "body": """
<p>Sitenize gelen ya da İnstagram profilinize bakan kişilerin çoğu ilk ziyarette satın almaz, mesaj atmaz. Ürünü sepete ekler, fiyatı görür, “sonra bakarım” der ve çıkar. Yeniden hedefleme (İngilizcede retargeting), bu kişilere ikinci kez ve daha uygun bir mesajla ulaşmanın yoludur. Bu yazıda Meta'da (Facebook ve İnstagram) yeniden hedeflemeyi nasıl kurduğumuzu, hangi kitlelerin kullanılabildiğini ve dikkat etmeniz gereken kuralları anlatıyoruz.</p>
<h2>Yeniden hedefleme nedir, neden işe yarar?</h2>
<p>Yeniden hedefleme, işletmenizi zaten tanıyan kişilere reklam göstermektir. Meta'da bunun aracı <strong>özel hedef kitledir</strong> (Custom Audience). Soğuk kitleye yani sizi hiç duymamış kişilere gösterilen reklam önce tanıtmak zorundadır; yeniden hedefleme reklamı ise “Baktığınız ürün hâlâ stokta”, “Sorunuzu WhatsApp'tan sorabilirsiniz” gibi bir sonraki adıma odaklanabilir. Bu yüzden biz e-ticaret hesaplarında yeniden hedeflemeyi ayrı bir kampanya ya da reklam seti olarak kurmayı ve bütçesini ana kampanyadan ayrı izlemeyi öneriyoruz. Aynı özel hedef kitleleri yeni müşteri bulmak için kaynak olarak da kullanabilirsiniz; bunu [[post:benzer-kitle|benzer hedef kitle (lookalike) rehberimizde]] anlattık.</p>
<h2>Facebook'ta yeniden hedefleme (retargeting) nasıl çalışır?</h2>
<p>Site ziyaretçilerine yeniden reklam göstermenin arkasında basit bir zincir var: sitenizdeki Meta Pikseli ziyaretleri ve etkinlikleri kaydeder, siz bu kayıtlara bir kural koyarak özel hedef kitle oluşturursunuz, Meta da kurala uyan kişileri kitleye ekleyip süresi dolanları çıkarır. Meta'nın piksel dokümanı bunu, site ziyaretçilerini sitenizde yaptıkları işlemlere göre gruplara ayırmak olarak tanımlar ve bunun için pikselin temel kodunun kurulu olması, standart ya da özel etkinlikleri izliyor olması gerektiğini belirtir (<a href="https://developers.facebook.com/documentation/meta-pixel/implementation/custom-audiences" target="_blank" rel="noopener">Meta for Developers, piksel ile özel hedef kitleler</a>).</p>
<p>Kural koyarken kullanabileceğiniz başlıca bilgiler şunlardır (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/audience-rules" target="_blank" rel="noopener">Meta for Developers, kitle kuralları</a>):</p>
<ul>
<li><strong>Sayfa adresi:</strong> Belirli bir sayfayı ya da adresinde “ayakkabi” gibi bir ifade geçen sayfaları ziyaret edenler.</li>
<li><strong>Etkinlik:</strong> Ürün görüntüleme (ViewContent), sepete ekleme (AddToCart), kayıt gibi piksel etkinliklerini tetikleyenler.</li>
<li><strong>Etkinlik bilgileri:</strong> Kategori ya da fiyat gibi etkinlikle gönderilen bilgiler; örneğin belirli bir fiyatın üzerindeki ürünlere bakanlar.</li>
<li><strong>Sıklık ve sitede geçirilen süre:</strong> Bir etkinliği kaç kez yaptığı ya da sitede ne kadar zaman geçirdiği gibi toplu ölçütler.</li>
</ul>
<p>Meta'nın web sitesi özel hedef kitleleri dokümanına göre kitle, seçtiğiniz saklama süresine göre otomatik güncellenir; kitleyi oluştururken “önceki ziyaretleri dahil et” seçeneğiyle oluşturma tarihinden önceki site trafiği de en fazla 180 gün geriye dönük olarak kitleye alınabilir. Kişi ekleme ve çıkarma işlemlerinin yansıması birkaç saat sürebilir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences" target="_blank" rel="noopener">Meta for Developers, web sitesi özel hedef kitleleri</a>). Pratikte bu, pikseli bugün doğru kurarsanız yeniden hedefleme kitlelerinizin her gün kendiliğinden tazelendiği anlamına gelir.</p>
<p>E-ticaret hesaplarında ilk kurduğumuz site kitleleri genellikle şunlardır:</p>
<table>
<thead><tr><th>Kitle</th><th>Kural</th><th>Önerdiğimiz süre</th></tr></thead>
<tbody>
<tr><td>Tüm site ziyaretçileri</td><td>Sitenizi ziyaret eden herkes</td><td>30–90 gün</td></tr>
<tr><td>Ürün görüntüleyenler</td><td>ViewContent etkinliği; satın alanlar hariç</td><td>14–30 gün</td></tr>
<tr><td>Sepeti terk edenler</td><td>AddToCart var, Purchase yok</td><td>7–14 gün</td></tr>
<tr><td>Belirli sayfaya bakanlar</td><td>Adres, örneğin fiyat ya da kampanya sayfasını içeriyor</td><td>30 gün</td></tr>
</tbody>
</table>
<p>Bu süreler bizim başlangıç noktamızdır, kural değildir; sitenizin trafiği azsa kitlenin reklam yayınlayacak kadar dolması için süreleri uzatın.</p>
<h2>Meta'da hangi kitlelere yeniden reklam gösterebilirsiniz?</h2>
<table>
<thead><tr><th>Kitle kaynağı</th><th>Kimleri kapsar?</th><th>En uzun süre</th></tr></thead>
<tbody>
<tr><td>Web sitesi ziyaretçileri</td><td>Sitenizi ziyaret eden, ürün görüntüleyen, sepete ekleyen kişiler (piksel gerekir)</td><td>180 gün</td></tr>
<tr><td>İnstagram işletme hesabı</td><td>Profilinizi ziyaret eden, gönderilerinizle etkileşime giren kişiler</td><td>730 gün</td></tr>
<tr><td>Facebook sayfası</td><td>Sayfanızla etkileşime giren kişiler</td><td>730 gün</td></tr>
<tr><td>Potansiyel müşteri formu</td><td>Formunuzu açan veya dolduran kişiler</td><td>90 gün</td></tr>
<tr><td>Müşteri listesi</td><td>Elinizdeki e-posta ve telefon listesiyle eşleşen kişiler</td><td>Listeyi siz güncellersiniz</td></tr>
</tbody>
</table>
<p>Süreler Meta'nın geliştirici dokümanlarından: web sitesi özel hedef kitlelerinde saklama süresi 1 ile 180 gün arasında seçiliyor (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences" target="_blank" rel="noopener">Meta for Developers, web sitesi özel hedef kitleleri</a>). Etkileşim kitlelerinde İnstagram işletme profili ve Facebook sayfası için en fazla 730 gün, potansiyel müşteri reklamları için 90 gün uygulanıyor (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/engagement-custom-audiences" target="_blank" rel="noopener">Meta for Developers, etkileşim özel hedef kitleleri</a>).</p>
<h2>Meta'da yeniden hedefleme adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Ölçümü kontrol edin.</strong> Site ziyaretçilerine reklam göstermek için sitenizde Meta Pikseli olmalı ve ürün görüntüleme, sepete ekleme, satın alma gibi etkinlikler doğru gelmeli. Tarayıcı kaynaklı kayıpları azaltmak için [[post:donusum-api|Meta Dönüşüm API kurulumunu]] da yapmanızı öneriyoruz.</li>
<li><strong>Özel hedef kitle şartlarını kabul edin.</strong> Meta, web sitesi ve etkileşim kitlesi oluşturmadan önce reklam hesabının Özel Hedef Kitle Hizmet Şartları'nı Reklam Yöneticisi'nde kabul etmesini istiyor.</li>
<li><strong>Kitleyi oluşturun.</strong> Reklam Yöneticisi'nde Hedef Kitleler bölümüne girip “Hedef kitle oluştur → Özel hedef kitle” seçin ve kaynağı belirleyin: web sitesi, İnstagram hesabı, Facebook sayfası, form ya da müşteri listesi.</li>
<li><strong>Süreyi ve kuralı seçin.</strong> Örneğin “son 30 günde sepete ekleyip satın almayanlar” ya da “son 90 günde İnstagram profilinizle etkileşime girenler”. Kısa süreli kitle daha sıcaktır ama daha küçüktür.</li>
<li><strong>Satın alanları hariç tutun.</strong> Satın alma etkinliği gelen kişileri reklam setinden çıkarın; aynı ürünü yeni almış birine o ürünün reklamını göstermek bütçe kaybıdır.</li>
<li><strong>Kitleye uygun reklam hazırlayın.</strong> Baktığı ürünü, sık sorulan bir soruya cevabı, kargo ve iade bilgisini ya da müşteri yorumlarını gösterin. Tanıtım reklamını aynen tekrar etmeyin. Ürün sayınız fazlaysa her kişiye baktığı ürünü otomatik göstermek için [[post:katalog|Meta katalog reklamı kurulumuna]] bakın.</li>
<li><strong>Sıklığı izleyin.</strong> Küçük kitlelerde aynı kişi reklamı kısa sürede çok kez görebilir. Reklam Yöneticisi'nde sıklık sütununu takip edin, yükseldiğinde reklamı yenileyin ya da süreyi uzatın.</li>
</ol>
<p>Bu kurulum “Öne Çıkar” butonuyla yapılamaz; özel hedef kitle, hariç tutma ve ayrı bütçe için Reklam Yöneticisi gerekir. Farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</p>
<h2>Müşteri listesiyle yeniden hedefleme nasıl yapılır?</h2>
<p>Elinizde müşteri e-postaları ve telefonları varsa bunları Meta'ya yükleyip eşleşen kişilerden kitle oluşturabilirsiniz. Meta'nın dokümanına göre bu veriler SHA256 ile hash'lenmelidir; Reklam Yöneticisi'nden yüklemede bu işlem yükleme sırasında yapılır, API ile gönderiyorsanız göndermeden önce siz hash'lersiniz (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers, müşteri listesi özel hedef kitleleri</a>). Listeyi yalnızca kişisel verilerin bu amaçla işlenmesine dair hukuki dayanağınız varsa kullanın; KVKK kapsamındaki aydınlatma ve izin yükümlülüklerinizi ayrıca gözden geçirin.</p>
<h2>Yeniden hedeflemede hangi kurallara dikkat etmelisiniz?</h2>
<p>Meta, 2 Eylül 2025 itibarıyla belirli bir sağlık durumunu ya da finansal durumu çağrıştıran özel ve benzer hedef kitlelerin işaretleneceğini ve reklam kampanyalarında kullanılmasının engelleneceğini duyurdu (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Kitlelerinizi “diyabet ürünü bakanlar” ya da “kredi başvurusu yapanlar” gibi isimlerle ve kurallarla oluşturmayın. Ayrıca Meta'ya göre iki yıldan uzun süredir hiçbir aktif reklam setinde kullanılmayan kitleler silinmek üzere işaretleniyor; eski kitlelerinizi düzenli kontrol edin.</p>
<p>Reklam metninde de dikkatli olun: kişiye “Sitemizde şu ürüne baktınız” gibi onu izlediğinizi hissettiren ifadeler yerine ürünü ve faydasını anlatın.</p>
<h2>Yeniden hedefleme reklamı neden sonuç getirmiyor?</h2>
<ul>
<li><strong>Kitle çok küçük:</strong> Günlük ziyaretçisi az olan bir sitede 7 günlük sepet kitlesi reklamın yayınlanmasına yetmeyebilir. Süreyi uzatın ya da birkaç kaynağı birleştirin.</li>
<li><strong>Piksel etkinlikleri eksik:</strong> Sepete ekleme veya satın alma etkinliği gelmiyorsa kitle de oluşmaz, hariç tutma da çalışmaz.</li>
<li><strong>Reklam ilk reklamın aynısı:</strong> Kişi teklifi zaten gördü; ikinci reklam yeni bir bilgi ya da sebep vermeli.</li>
<li><strong>Sorun teklifte ya da sitede:</strong> Gösterim olduğu hâlde mesaj ya da satış gelmiyorsa [[post:mesaj-gelmiyor|gösterim alıp sonuç getirmeyen reklamların sebeplerine]] bakın.</li>
<li><strong>Sonuç ana kampanyayla karışıyor:</strong> Yeniden hedefleme reklam setinin harcamasını ve getirdiği satışı ayrı izleyin; bunun için [[post:roas|ROAS nasıl hesaplanır rehberimizdeki]] formülü reklam seti bazında kullanabilirsiniz.</li>
</ul>
<h2>Nasıl destek alabilirsiniz?</h2>
<p>Piksel, Dönüşüm API, katalog ve yeniden hedefleme kurulumunu reklam yönetimiyle birlikte ele aldığımız [[services|e-ticaret büyüme hizmetimize]] bakabilirsiniz. Teklifleri karşılaştırıyorsanız [[post:ajans-secimi|Meta reklam ajansı seçerken sorulacak 9 soru]] işinizi kolaylaştırır. Kitleleri kendiniz kurmayı öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kendi reklam hesabınız üzerinde birlikte çalışıyoruz.</p>
""",
    "faq": [
      ("Yeniden hedefleme için piksel şart mı?", "Site ziyaretçilerine yeniden reklam göstermek için evet, sitenizde Meta Pikseli kurulu olmalıdır. İnstagram, Facebook sayfası, form ve müşteri listesi kitleleri için piksel gerekmez."),
      ("Site ziyaretçilerini en fazla kaç gün geriye dönük hedefleyebilirim?", "Meta'nın dokümanına göre web sitesi özel hedef kitlelerinde saklama süresi 1 ile 180 gün arasında seçilebilir. İnstagram işletme profili ve Facebook sayfası etkileşim kitlelerinde bu süre 730 güne kadar çıkar."),
      ("Satın alanlara tekrar reklam gösterilir mi?", "Aynı ürünü yeni satın alan kişileri reklam setinden hariç tutmanızı öneriyoruz. Tamamlayıcı ürün veya tekrar alım gerektiren ürünler için ayrı bir reklam setiyle onlara farklı bir teklif gösterebilirsiniz."),
      ("Yeniden hedefleme Öne Çıkar ile yapılabilir mi?", "Hayır. Özel hedef kitle seçmek, satın alanları hariç tutmak ve ayrı bütçe vermek için Meta Reklam Yöneticisi'ni kullanmanız gerekir."),
      ("Facebook'ta yeniden hedefleme nasıl çalışır?", "Sitenizdeki Meta Pikseli ziyaretleri ve ürün görüntüleme, sepete ekleme gibi etkinlikleri kaydeder. Siz bu kayıtlara göre bir kural ve süre belirleyerek özel hedef kitle oluşturursunuz; Meta kurala uyan kişileri kitleye ekler, süresi dolanları çıkarır ve kitleyi reklam setinizde kullanabilirsiniz."),
      ("Retargeting ile remarketing aynı şey mi?", "Günlük kullanımda ikisi de sizi daha önce tanıyan kişilere yeniden ulaşmayı anlatır. Meta tarafında bu iş özel hedef kitlelerle yapılır; Türkçede “yeniden hedefleme” ya da “yeniden pazarlama” olarak da geçer."),
    ],
  },
  "en": {
    "slug": "facebook-retargeting-ads",
    "title": "Facebook retargeting: how it works and how to set it up",
    "desc": "How Facebook retargeting works: the Meta Pixel feeds website audiences you show ads to again. Step-by-step setup, audience rules, windows and common mistakes.",
    "answer": "Facebook retargeting means building a Custom Audience from people who visited your website, engaged with your Instagram or Facebook account, or are on your customer list, and showing them a dedicated ad. You create Custom Audiences under Audiences in Ads Manager; website audiences need the Meta Pixel installed on your site.",
    "body": """
<p>Most people who land on your site or browse your Instagram profile don't buy or message on the first visit. They add something to the cart, check the price, think “I'll come back later” and leave. Retargeting is how you reach them a second time with a message that fits where they are. Here's how we set up retargeting on Meta (Facebook and Instagram), which audiences you can use and the rules worth knowing.</p>
<h2>What is retargeting and why does it work?</h2>
<p>Retargeting means showing ads to people who already know your business. On Meta, the tool for it is the <strong>Custom Audience</strong>. An ad shown to a cold audience has to introduce you first; a retargeting ad can focus on the next step instead — “The item you looked at is still in stock” or “Ask us anything on WhatsApp.” That's why, on e-commerce accounts, we set retargeting up as its own campaign or ad set and track its budget separately from prospecting. The same Custom Audiences can also be the source for finding new customers, which we cover in our [[post:benzer-kitle|guide to Meta lookalike audiences]].</p>
<h2>How does Facebook retargeting work?</h2>
<p>Website retargeting on Facebook and Instagram runs on a simple chain: the Meta Pixel on your site records visits and events, you set a rule on that data to create a Custom Audience, and Meta keeps adding the people who match the rule and dropping those whose window has expired. Meta's Pixel documentation describes this as segmenting your website visitors into groups based on the actions they took on your site, and it requires the Pixel base code to be installed and tracking standard events, custom events or custom conversions (<a href="https://developers.facebook.com/documentation/meta-pixel/implementation/custom-audiences" target="_blank" rel="noopener">Meta for Developers, Pixel Custom Audiences</a>).</p>
<p>The main things a website retargeting rule can use are (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/audience-rules" target="_blank" rel="noopener">Meta for Developers, audience rules</a>):</p>
<ul>
<li><strong>Page URL:</strong> people who visited a specific page, or any page whose URL contains a word such as “shoes”.</li>
<li><strong>Event:</strong> people who fired a Pixel event such as ViewContent, AddToCart or a sign-up.</li>
<li><strong>Event details:</strong> data sent with the event, such as category or price — for example, people who viewed products above a certain price.</li>
<li><strong>Frequency and time spent:</strong> aggregate criteria such as how many times someone did something or how much time they spent on your site.</li>
</ul>
<p>According to Meta's website Custom Audiences guide, the audience updates automatically based on the retention window you set, and the prefill option can include website activity recorded before you created the audience, up to 180 days back. Adding or removing people can take a few hours to show up (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/website-custom-audiences" target="_blank" rel="noopener">Meta for Developers, website Custom Audiences</a>). In practice, once the Pixel is set up correctly, your retargeting audiences refresh themselves every day.</p>
<p>These are the website audiences we usually build first on e-commerce accounts:</p>
<table>
<thead><tr><th>Audience</th><th>Rule</th><th>Window we start with</th></tr></thead>
<tbody>
<tr><td>All website visitors</td><td>Anyone who visited your site</td><td>30–90 days</td></tr>
<tr><td>Product viewers</td><td>ViewContent, excluding purchasers</td><td>14–30 days</td></tr>
<tr><td>Cart abandoners</td><td>AddToCart without Purchase</td><td>7–14 days</td></tr>
<tr><td>Key page visitors</td><td>URL contains your pricing or offer page</td><td>30 days</td></tr>
</tbody>
</table>
<p>Treat these windows as a starting point, not a rule: on a low-traffic site, widen them so the audience grows large enough to deliver.</p>
<h2>Which audiences can you retarget on Meta?</h2>
<table>
<thead><tr><th>Audience source</th><th>Who it includes</th><th>Maximum window</th></tr></thead>
<tbody>
<tr><td>Website visitors</td><td>People who visited, viewed a product or added to cart (needs the Pixel)</td><td>180 days</td></tr>
<tr><td>Instagram business account</td><td>People who visited your profile or engaged with your posts</td><td>730 days</td></tr>
<tr><td>Facebook Page</td><td>People who engaged with your Page</td><td>730 days</td></tr>
<tr><td>Lead form</td><td>People who opened or submitted your form</td><td>90 days</td></tr>
<tr><td>Customer list</td><td>People matched from your email and phone list</td><td>You keep the list updated</td></tr>
</tbody>
</table>
<p>The windows come from Meta's developer docs: website Custom Audiences take a retention period between 1 and 180 days (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/website-custom-audiences" target="_blank" rel="noopener">Meta for Developers, website Custom Audiences</a>). For engagement audiences, Instagram business profiles and Facebook Pages allow up to 730 days, and lead ads up to 90 days (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/engagement-custom-audiences" target="_blank" rel="noopener">Meta for Developers, engagement Custom Audiences</a>).</p>
<h2>How do you set up retargeting on Meta, step by step?</h2>
<ol>
<li><strong>Check your tracking.</strong> To retarget site visitors you need the Meta Pixel on your site, with events such as ViewContent, AddToCart and Purchase firing correctly. To cut browser-side data loss, we also recommend [[post:donusum-api|setting up the Meta Conversions API]].</li>
<li><strong>Accept the Custom Audience terms.</strong> Meta requires the ad account to accept the Custom Audiences Terms of Service in Ads Manager before creating website or engagement audiences.</li>
<li><strong>Create the audience.</strong> In Ads Manager, open Audiences, choose “Create audience → Custom audience” and pick the source: website, Instagram account, Facebook Page, lead form or customer list.</li>
<li><strong>Choose the window and the rule.</strong> For example, “added to cart in the last 30 days but didn't purchase,” or “engaged with your Instagram profile in the last 90 days.” Shorter windows are warmer but smaller.</li>
<li><strong>Exclude buyers.</strong> Remove people who fired a Purchase event; showing a product ad to someone who just bought it wastes budget.</li>
<li><strong>Write ads for that audience.</strong> Show the product they viewed, answer a common objection, explain shipping and returns, or share customer reviews. Don't just rerun the intro ad. With a large product range, [[post:katalog|Meta catalog ads]] can show each person the exact product they viewed.</li>
<li><strong>Watch frequency.</strong> Small audiences can see the same ad many times quickly. Keep an eye on the Frequency column in Ads Manager and refresh the creative or widen the window when it climbs.</li>
</ol>
<p>None of this is possible with the Boost button: Custom Audiences, exclusions and a separate budget all need Ads Manager. We cover the difference in our [[post:one-cikar|Boost vs Ads Manager comparison]].</p>
<h2>How do you retarget with a customer list?</h2>
<p>If you have customer emails and phone numbers, you can upload them to Meta and build an audience from the people it matches. Meta's documentation says this data must be hashed with SHA256; uploads through Ads Manager handle this during upload, while API integrations hash it before sending (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers, customer file Custom Audiences</a>). Only use a list if you have a lawful basis to process that personal data for advertising, and check your privacy notice and consent obligations.</p>
<h2>What rules apply to retargeting audiences?</h2>
<p>Meta has announced that from September 2, 2025, Custom and Lookalike Audiences suggesting specific health conditions or financial status are flagged and blocked from use in ad campaigns (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Don't build or name audiences like “viewed diabetes products” or “started a loan application.” Meta also says audiences that haven't been used in any active ad set for over two years are flagged for deletion, so review old audiences regularly.</p>
<p>Watch the ad copy too: instead of lines like “We saw you looking at this,” which feel like being watched, talk about the product and why it's worth it.</p>
<h2>Why isn't my retargeting ad getting results?</h2>
<ul>
<li><strong>The audience is too small:</strong> on a low-traffic site, a 7-day add-to-cart audience may not be enough to deliver. Widen the window or combine sources.</li>
<li><strong>Pixel events are missing:</strong> if AddToCart or Purchase isn't firing, the audience won't build and exclusions won't work.</li>
<li><strong>It's the same ad again:</strong> they've already seen the offer; the second ad needs new information or a new reason.</li>
<li><strong>The problem is the offer or the site:</strong> if you get impressions but no messages or sales, work through [[post:mesaj-gelmiyor|why an ad gets impressions but no results]].</li>
<li><strong>Results are blended with prospecting:</strong> track the retargeting ad set's spend and sales on their own, using the formula in our [[post:roas|guide to calculating ROAS]] at ad set level.</li>
</ul>
<h2>How can we help?</h2>
<p>Our [[services|e-commerce growth service]] covers Pixel, Conversions API, catalog and retargeting setup together with ad management. Comparing providers? See [[post:ajans-secimi|what a Facebook retargeting agency should include]]. If you'd rather build audiences yourself, our [[training|live Meta ads training]] works through it on your own ad account.</p>
""",
    "faq": [
      ("Do I need the Pixel for retargeting?", "To retarget website visitors, yes: the Meta Pixel must be installed on your site. Instagram, Facebook Page, lead form and customer list audiences don't need the Pixel."),
      ("How far back can I retarget website visitors?", "According to Meta's documentation, website Custom Audiences take a retention window between 1 and 180 days. Instagram business profile and Facebook Page engagement audiences go up to 730 days."),
      ("Should I retarget people who already bought?", "We recommend excluding recent buyers of the same product. For add-ons or repeat-purchase products, use a separate ad set with a different offer."),
      ("Can I retarget with the Boost button?", "No. Choosing a Custom Audience, excluding buyers and setting a separate budget all require Meta Ads Manager."),
      ("What is retargeting in Meta ads?", "Retargeting means showing ads to people who already know you: website visitors, people who engaged with your Instagram or Facebook account, or customers on your own list. On Meta you do it by building a Custom Audience from them and using it in an Ads Manager campaign."),
      ("How does Facebook retargeting work?", "The Meta Pixel on your site records visits and events such as ViewContent and AddToCart. You create a Custom Audience with a rule and a time window on that data; Meta adds people who match, removes them when the window expires, and you use the audience in an ad set."),
      ("Is retargeting the same as remarketing?", "In everyday use both mean reaching people who already interacted with your business. On Meta it's done with Custom Audiences; “remarketing” is the term Google Ads uses for the same idea."),
    ],
  },
},
{
  "key": "guzellik",
  "date": "2026-12-04",
  "updated": "2026-12-27",
  "minutes": 8,
  "cat": ("Güzellik & Wellness", "Beauty & Wellness"),
  "related": ["mesaj-gelmiyor", "whatsapp-reklami", "yeniden-hedefleme"],
  "tr": {
    "slug": "guzellik-salonu-reklami-nasil-yapilir",
    "title": "Güzellik salonu reklamları: Meta'da adım adım rehber",
    "desc": "Güzellik salonu reklamları nasıl yapılır? Meta'da kampanya hedefi, hedef kitle ve Advantage+ ayarı, hizmete göre reklam fikirleri ve 18 yaş kuralı.",
    "answer": "Güzellik salonu reklamlarını Meta Reklam Yöneticisi'nde mesaj hedefiyle kurun, konumu salonunuzun çevresindeki birkaç kilometreyle sınırlayın ve reklamda tek bir hizmeti fiyatıyla gösterin. Estetik işlem ve kilo verme hizmetlerinde reklamı 18 yaş ve üzerine hedefleyin; kişinin görünüşünü kötüleyen ya da öncesi-sonrası kıyaslayan görsellerden kaçının, çünkü Meta bunları reddedebilir.",
    "body": """
<p>Güzellik salonları, cilt bakım merkezleri ve wellness stüdyoları için müşteri genellikle salonun yakınında yaşayan ya da çalışan kişilerdir. Buna rağmen çoğu salon reklama İnstagram'daki bir gönderiyi “Öne Çıkar” ile tüm şehre yayarak başlar; beğeni gelir, randevu gelmez. Bu yazıda Meta'da (Facebook ve İnstagram) güzellik salonu reklamlarını nasıl kurduğumuzu, kuaför, tırnak, cilt bakımı ve spa hizmetleri için hangi reklam fikirlerini kullandığımızı, reklam politikalarında en sık takılınan noktaları ve Türkiye'de dikkat etmeniz gereken kuralları anlatıyoruz.</p>
<h2>Güzellik salonu reklamı için hangi kampanya hedefi seçilmeli?</h2>
<p>Salonlarda randevu çoğunlukla bir soruyla başlar: “Fiyat nedir?”, “Cumartesi boşluk var mı?” Bu yüzden biz çoğu salon için <strong>Etkileşim</strong> hedefinde WhatsApp ya da İnstagram mesajını öneriyoruz. Mesaj reklamının kurulumunu [[post:whatsapp-reklami|WhatsApp reklamı nasıl yapılır]] rehberimizde adım adım anlattık. Online randevu sisteminiz varsa <strong>Trafik</strong> ya da <strong>Satış</strong> hedefiyle randevu sayfasına yönlendirebilirsiniz; ancak bunun için sitenizde ölçüm kurulu olmalı. Yeni açılan bir salonu çevrede tanıtmak için Bilinirlik hedefi işe yarar, ama tek başına randevu getirmesini beklemeyin. “Öne Çıkar” butonunun neden sınırlı kaldığını [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</p>
<table>
<thead><tr><th>Amacınız</th><th>Kampanya hedefi</th><th>Ne beklemeli?</th></tr></thead>
<tbody>
<tr><td>Randevu sorusu almak</td><td>Etkileşim (mesaj)</td><td>WhatsApp/İnstagram'dan fiyat ve gün soruları; hızlı cevap gerekir</td></tr>
<tr><td>Online randevu almak</td><td>Trafik veya satış</td><td>Randevu sayfasına ziyaret; ölçüm kurulu olmalı</td></tr>
<tr><td>Yeni salonu tanıtmak</td><td>Bilinirlik</td><td>Çevrede erişim; talep daha sonra gelir</td></tr>
</tbody>
</table>
<h2>Güzellik salonu reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Tek bir hizmet seçin.</strong> Cilt bakımı, kalıcı makyaj, epilasyon ve manikürü aynı reklama koymak yerine her reklamda tek bir hizmeti anlatın.</li>
<li><strong>Hedefi belirleyin.</strong> Yukarıdaki tabloya göre çoğu salon için mesaj hedefi yeterlidir.</li>
<li><strong>Konumu salonun çevresiyle sınırlayın.</strong> Reklam Yöneticisi'nde salonunuzun adresine iğne bırakıp çevresine yarıçap verebilirsiniz. Meta'nın dokümanına göre adres çevresindeki yarıçap 1 ile 80 kilometre arasında seçilebiliyor (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). Şehir içindeki bir salon için birkaç kilometre çoğu zaman yeterlidir.</li>
<li><strong>Yaş sınırını kontrol edin.</strong> Estetik işlem veya kilo verme hizmeti tanıtıyorsanız yaşı 18 ve üzeri olarak ayarlayın (aşağıda anlattık).</li>
<li><strong>Gerçek salon görüntüsü kullanın.</strong> Salonunuzun içi, ekibiniz ve uygulamanın nasıl yapıldığını gösteren kısa bir video, stok görsellerden daha fazla güven verir.</li>
<li><strong>Metne hizmeti, süresini ve fiyatı ya da başlangıç fiyatını yazın.</strong> Fiyatı gizlemek, “fiyat nedir?” diye yazıp bir daha dönmeyen kişilerle mesaj kutunuzu doldurur.</li>
<li><strong>Hazır cevapları ayarlayın ve hızlı dönün.</strong> Fiyat, adres ve uygun günler için hazır mesajlar, ilk cevabı hızlandırır; randevuya dönüşen konuşmalar genellikle hızlı cevap verilenlerdir.</li>
</ol>
<h2>Güzellik salonu reklamları için hangi reklam fikirleri işe yarar?</h2>
<p>Aynı salonda bile kuaför, tırnak, cilt bakımı ve spa hizmetleri farklı şekilde satın alınır: Saç kesimi için çoğu kişi fiyatı ve ekibi görmek ister, tırnak tasarımında model seçer, cilt bakımında ise uygulamanın nasıl yapıldığını merak eder. Biz reklam fikrini bu karara göre seçiyoruz:</p>
<table>
<thead><tr><th>Hizmet</th><th>Reklamda ne gösterilir?</th><th>Önerdiğimiz biçim</th></tr></thead>
<tbody>
<tr><td>Kuaför (kesim, boya, fön)</td><td>Ekip, salon ve işlem sırasında çekilmiş kısa video; fiyat ya da başlangıç fiyatı</td><td>Dikey kısa video + WhatsApp/İnstagram mesajı</td></tr>
<tr><td>Tırnak ve manikür</td><td>Farklı tasarımlar, paket içerikleri, hijyen düzeni</td><td>Carousel: her kartta bir tasarım ya da paket</td></tr>
<tr><td>Cilt bakımı</td><td>Uygulamanın adımları, süresi ve kimler için uygun olduğu</td><td>Video + mesaj hedefi</td></tr>
<tr><td>Spa ve masaj</td><td>Ortam, paket içeriği, hediye çeki seçenekleri</td><td>Görsel ya da carousel; özel günlerden önce</td></tr>
</tbody>
</table>
<p>Birden fazla hizmeti ya da paketi tanıtacaksanız carousel biçimi işinizi kolaylaştırır: Her kart kendi görseli veya videosuyla gösterilir. Meta'nın dokümanına göre carousel reklamda çoğu hedef için en az iki kart gerekir (<a href="https://developers.facebook.com/documentation/ads-commerce/instagram/ads-api/guides/carousel-ads" target="_blank" rel="noopener">Meta for Developers</a>). Yine de her kartı ayrı bir hizmete ayırın; aynı kartta beş hizmet saymak, tek hizmet kuralını bozar.</p>
<p>Salon reklamlarında en verimli kitlelerden biri, sizi zaten tanıyan kişilerdir: İnstagram hesabınızla etkileşime girenler, daha önce mesaj atıp randevu almayanlar ya da sitenizdeki fiyat sayfasını ziyaret edenler. Bu kişilere yeni dönem fiyatını veya boş saatleri hatırlatan ayrı bir reklam açmak, soğuk kitleye göre genellikle daha kısa bir karar süreci demektir. Kurulumu [[post:yeniden-hedefleme|Meta'da yeniden hedefleme nasıl yapılır]] yazımızda anlattık.</p>
<h2>Güzellik salonu reklamlarında hedef kitle nasıl seçilir?</h2>
<p>Güzellik salonu reklamlarında hedef kitleyi üç katmanda düşünüyoruz: salonun çevresindeki konum, yaş sınırı ve Meta'nın otomatik kitle genişletmesi (Advantage+ kitle). Meta'nın dokümanına göre Advantage+ kitle açıkken konum, minimum yaş, dil ve hariç tutulan özel hedef kitleler kesin sınır olarak kalır; sistem kitleyi yalnızca bu sınırların içinde genişletir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). Yani salonunuzun çevresine verdiğiniz yarıçap ve 18 yaş alt sınırı korunur; ilgi alanı ya da cinsiyet gibi diğer seçimler ise kesin bir sınır olarak çalışmaz.</p>
<p>Aynı dokümana göre Advantage+ kitle açıkken maksimum yaş 65'e sabitlenir ve minimum yaş en fazla 25 olarak ayarlanabilir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). Hizmetinizi yalnızca belirli bir yaş aralığına göstermek zorundaysanız Advantage+ kitleyi kapatıp klasik kitle seçeneklerini kullanmanız gerekir; çoğu salon için buna gerek yoktur.</p>
<table>
<thead><tr><th>Kitle ayarı</th><th>Önerimiz</th><th>Neden?</th></tr></thead>
<tbody>
<tr><td>Konum</td><td>Salon adresi çevresinde birkaç kilometrelik yarıçap</td><td>Advantage+ açıkken de kesin sınır olarak korunur</td></tr>
<tr><td>Yaş</td><td>Estetik işlem ve kilo verme hizmetinde 18+; diğer hizmetlerde geniş</td><td>Meta'nın 18 yaş kuralı; Advantage+ açıkken minimum yaş 18–25 arasında seçilebilir</td></tr>
<tr><td>Cinsiyet</td><td>Hizmet kime yönelikse bunu görselde ve metinde açıkça söyleyin</td><td>Advantage+ açıkken cinsiyet seçimi kesin sınır değildir; doğru kişiyi reklamın kendisi çeker</td></tr>
<tr><td>İlgi alanları</td><td>Güzellik, cilt bakımı, saç bakımı gibi birkaç ilgi alanını öneri olarak ekleyin</td><td>Meta'ya kimi aradığınızı söyler; konumu daraltılmış bir kitlede fazla katman eklemek erişimi gereksiz küçültür</td></tr>
<tr><td>Hariç tutma</td><td>Son dönemde randevu alan müşterileriniz (özel hedef kitle)</td><td>Bütçenin zaten gelen müşterilere harcanmasını önler</td></tr>
</tbody>
</table>
<p>Eski kayıtlı kitlelerinizi de kontrol edin. MediaPost'un aktardığına göre Meta bazı ayrıntılı hedefleme seçeneklerini birleştirdi ve kullanılamayan seçenekleri içeren reklam setlerinin 15 Ocak 2026'dan itibaren yayını durduracağını duyurdu (<a href="https://www.mediapost.com/publications/article/408262/meta-further-consolidates-ad-targeting-options" target="_blank" rel="noopener">MediaPost</a>). Aylardır dokunulmamış bir kayıtlı kitleyle açtığınız reklam bu yüzden yayına girmeyebilir.</p>
<h3>Örnek: Cilt bakımı reklamı için kitle ayarı</h3>
<ol>
<li><strong>Konum:</strong> Salon adresine iğne bırakın ve birkaç kilometrelik yarıçap verin.</li>
<li><strong>Yaş:</strong> Hizmet estetik işlem değilse alt sınırı 18 bırakın; estetik işlemde 18'in altına inmeyin.</li>
<li><strong>Advantage+ kitle:</strong> Açık bırakın ve “cilt bakımı” gibi bir ilgi alanını kitle önerisi olarak ekleyin.</li>
<li><strong>Hariç tutma:</strong> Son 30 günde randevu alan müşterilerinizden oluşan özel hedef kitleyi hariç tutun.</li>
<li><strong>Sıcak kitleler için ayrı reklam seti:</strong> Müşteri listeniz yeterince büyükse ondan bir [[post:benzer-kitle|benzer hedef kitle (lookalike) oluşturup]] ayrı bir reklam setinde test edin.</li>
</ol>
<h2>Meta güzellik ve estetik reklamlarında nelere izin vermiyor?</h2>
<p>Meta'nın reklam standartlarına göre estetik cerrahi ve estetik işlemleri, kilo verme ürün ve hizmetlerini ve takviyeleri tanıtan reklamlar yalnızca 18 yaş ve üzerindeki kişilere hedeflenebilir (<a href="https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Reklam kurarken yaş alt sınırını 18'in altına bırakırsanız reklam reddedilebilir.</p>
<p>İkinci önemli kural görsellerle ilgili. Meta, sağlık ve görünümle ilgili ürünlerin reklamlarının kişide olumsuz bir öz algı yaratmaya çalışmamasını istiyor. Politika sayfasında uygun olmayan örnekler arasında kilo verme öncesi ve sonrası görselleri, cilt beyazlatma görselleri, kırışıklığa yakından odaklanan görseller ve yakın çekim karın kası fotoğrafı yer alıyor (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance" target="_blank" rel="noopener">Meta Reklam Standartları</a>). Aynı sayfaya göre makyaj ürünleri, saç kaynağı gibi kalıcı olmayan güzellik ürünleri bu politikanın kapsamında değil.</p>
<p>Pratikte biz şöyle ilerliyoruz:</p>
<ul>
<li>Öncesi-sonrası kıyaslama yerine uygulamanın kendisini, salonu ve rahat bir deneyimi gösteriyoruz.</li>
<li>“Kırışıklıklarınızdan utanıyor musunuz?” gibi kişinin görünüşünü hedef alan sorular yerine hizmetin ne olduğunu ve nasıl yapıldığını anlatıyoruz.</li>
<li>Yakın çekim kusur odaklı görseller kullanmıyoruz.</li>
</ul>
<p>Reklamınız reddedildi ya da onaylandığı hâlde yayına girmiyorsa [[post:gosterilmiyor|reklamın neden gösterilmediğini]] anlattığımız yazıdaki kontrolleri yapın.</p>
<h2>Türkiye'de güzellik salonu reklamında hangi kurallara dikkat etmelisiniz?</h2>
<p>Ticaret Bakanlığı, Ticari Reklam ve Haksız Ticari Uygulamalar Yönetmeliği'nde yapılan değişikliklerin 1 Temmuz 2026'da Resmî Gazete'de yayımlandığını duyurdu (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>). Bakanlığın açıklamasına göre salonları en çok ilgilendiren başlıklar şunlar:</p>
<ul>
<li><strong>İndirim reklamları:</strong> Hizmetlerde indirimden önceki fiyat olarak, indirimli fiyattan bir önceki fiyat esas alınıyor. “Önce 2.000, şimdi 1.000” gibi bir reklamda gösterdiğiniz eski fiyatın gerçekten uygulanmış olması gerekir.</li>
<li><strong>Fenomen iş birlikleri:</strong> Kazanç, indirimli ürün veya hizmet ya da etkinliğe katılım karşılığı yapılan paylaşımlarda “reklam” veya “tanıtım” ibaresi kullanılmalı. Ücretsiz bakım karşılığı paylaşım yapan bir hesap da bu kapsama girer.</li>
<li><strong>Yapay zekâ ile oluşturulan kişiler:</strong> Gerçek bir kişinin yapay zekâ ile oluşturulmuş dijital kopyasının hizmeti denemiş gibi gösterildiği ya da tavsiye ettiği reklamlar yasaklandı.</li>
<li><strong>Müşteri yorumları:</strong> Satın almanın doğrulanamadığı mecralardan alınan tüketici değerlendirmeleri reklamlarda yayınlanamıyor.</li>
</ul>
<p>Ayrıca botoks, dolgu gibi tıbbi işlemler güzellik salonu hizmeti değildir ve sağlık mevzuatına tabidir. Salonunuzda yapılmayan bir işlemi reklamda çağrıştırmayın; emin olmadığınız bir hizmetin reklamını vermeden önce hukuki destek alın.</p>
<h2>Güzellik salonu reklamı neden randevu getirmez?</h2>
<ul>
<li>Konumun tüm şehre açık bırakılması ve salona uzak kişilerden ilgisiz mesaj gelmesi.</li>
<li>Görüntüleme ya da etkileşim için optimize edilmiş, mesaj hedefi olmayan kampanyalar.</li>
<li>Reklamda hizmetin, süresinin ve fiyatın yazmaması.</li>
<li>Gelen mesajlara saatler sonra dönülmesi.</li>
</ul>
<p>Reklamınız gösterim alıyor ama kimse yazmıyorsa [[post:mesaj-gelmiyor|gösterim alıp mesaj getirmeyen reklamların 5 sebebi]] yazımızdaki kontrolleri sırayla yapın.</p>
<h2>Bütçeyi nasıl belirlemelisiniz?</h2>
<p>Güzellik salonları için tek bir doğru bütçe yok; maliyet bölgeye, hizmete ve çevredeki rekabete göre değişir. Biz her hizmet için dar bir konum ve iki üç farklı görselle başlayıp birkaç gün sonra mesaj getiren reklama bütçe kaydırmayı tercih ediyoruz. Bütçeyi aynı anda çok sayıda hizmete bölmek, hiçbirinin yeterli veri toplamamasına yol açar. Bir mesajın size değerinden geriye doğru bütçe hesabını [[post:reklam-butcesi|Meta reklam bütçesi ne kadar olmalı]] rehberimizde örnekle gösterdik. Birden fazla şubesi olan perakende işletmeleri için benzer yerel kurguyu [[post:magaza|mağaza reklamı nasıl yapılır]] rehberimizde anlattık.</p>
<h2>Nasıl destek alabilirsiniz?</h2>
<p>Salonunuz için kampanyayı birlikte kurgulamak isterseniz [[services|güzellik ve wellness işletmeleri için Meta reklam yönetimi]] hizmetimize bakabilirsiniz. Reklamları kendiniz yönetmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kurulumu kendi hesabınız üzerinde eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Güzellik salonu reklamı için Facebook mu İnstagram mı daha iyi?", "İkisi de Meta Reklam Yöneticisi'nden tek kampanyayla yönetilir. Yerleşimleri otomatik bırakıp hangi platformdan mesaj geldiğini raporlardan izlemek, baştan birini seçmekten daha sağlıklıdır."),
      ("Güzellik salonu reklamında öncesi-sonrası fotoğraf kullanılabilir mi?", "Meta, kilo verme öncesi ve sonrası, kırışıklık ya da cilt beyazlatma gibi görünüme odaklanan görselleri uygun olmayan örnekler arasında sayıyor. Reddedilme riskini azaltmak için uygulamanın kendisini ve salonu gösteren görselleri tercih edin."),
      ("Estetik işlem reklamı 18 yaş altına gösterilebilir mi?", "Hayır. Meta'nın reklam standartlarına göre estetik işlem ve kilo verme ürün ya da hizmetlerini tanıtan reklamlar yalnızca 18 yaş ve üzerindeki kişilere hedeflenebilir."),
      ("Güzellik salonu reklamında konum ne kadar geniş olmalı?", "Müşterilerin çoğu salona yakın yaşayan ya da çalışan kişilerdir. Meta'da adres çevresine 1 ile 80 kilometre arasında yarıçap verilebiliyor; şehir içindeki bir salon için birkaç kilometreyle başlamanızı öneriyoruz."),
      ("Kuaför ve tırnak salonu reklamları da aynı şekilde mi kurulur?", "Kurulum adımları aynıdır: mesaj hedefi, salon çevresine dar bir konum ve her reklamda tek hizmet. Değişen, reklamda gösterdiğiniz içeriktir; kuaförde ekip ve işlem videosu, tırnakta tasarımları gösteren carousel, cilt bakımında uygulamanın adımları daha açıklayıcı olur."),
      ("Güzellik salonu reklamında Advantage+ kitle açık mı kalmalı?", "Çoğu salon için evet. Meta'nın dokümanına göre Advantage+ kitle açıkken konum, minimum yaş, dil ve hariç tutulan özel hedef kitleler kesin sınır olarak korunur; salon çevresindeki yarıçapınız ve 18 yaş alt sınırı değişmez. Belirli bir yaş aralığıyla sınırlamanız gerekiyorsa kapatmanız gerekir, çünkü açıkken maksimum yaş 65'e sabitlenir."),
      ("Güzellik salonu reklamları yalnızca kadınlara mı gösterilmeli?", "Advantage+ kitle açıkken cinsiyet seçimi kesin bir sınır değildir. Hizmetiniz kime yönelikse bunu görselde ve metinde açıkça söylemek, doğru kişileri çekmenin daha güvenilir yoludur."),
      ("Güzellik salonu reklamında kimleri yeniden hedeflemeliyim?", "İnstagram hesabınızla etkileşime girenler, mesaj atıp randevu almayanlar ve sitenizi ziyaret edenler en sıcak kitlelerdir. Bu kişilere boş saatleri ya da yeni dönem fiyatını hatırlatan ayrı bir reklam açabilirsiniz."),
    ],
  },
  "en": {
    "slug": "beauty-salon-facebook-ads",
    "title": "Facebook ads for beauty salons: a step-by-step Meta guide",
    "desc": "Facebook ads for beauty salons, hair salons and spas: the right objective, who to target with Advantage+ audience, ad ideas by service and Meta's 18+ rule.",
    "answer": "Set up beauty salon ads in Meta Ads Manager with a messages objective, keep the location to a few kilometres around your salon and show one service with its price in each ad. Target cosmetic procedure and weight loss ads to people 18 and over, and avoid images that compare before and after or focus on flaws, because Meta can reject them.",
    "body": """
<p>For beauty salons, skin clinics and wellness studios, most clients live or work nearby. Yet many salons start advertising by boosting an Instagram post to the whole city: likes come in, bookings don't. Here's how we set up Facebook ads for beauty salons (and Instagram ads too), which ad ideas we use for hair, nails, skin care and spa services, the ad policies salons most often run into, and the rules that apply when you advertise in Turkey.</p>
<h2>Which campaign objective should a beauty salon use?</h2>
<p>Salon bookings usually start with a question: “How much is it?”, “Any slots on Saturday?” So for most salons we recommend the <strong>Engagement</strong> objective with WhatsApp or Instagram messages. We walk through the messaging setup in [[post:whatsapp-reklami|how to set up click-to-WhatsApp ads]]. If you have online booking, you can send people to your booking page with a <strong>Traffic</strong> or <strong>Sales</strong> objective, as long as measurement is set up on your site. Awareness helps introduce a new salon to the neighbourhood, but don't expect it to bring bookings on its own. We explain why the Boost button falls short in [[post:one-cikar|Boost post vs Ads Manager]].</p>
<table>
<thead><tr><th>Your goal</th><th>Objective</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Get booking enquiries</td><td>Engagement (messages)</td><td>Price and availability questions on WhatsApp/Instagram; needs fast replies</td></tr>
<tr><td>Take online bookings</td><td>Traffic or sales</td><td>Visits to your booking page; needs measurement</td></tr>
<tr><td>Launch a new salon</td><td>Awareness</td><td>Local reach; enquiries come later</td></tr>
</tbody>
</table>
<h2>How do you set up a beauty salon ad step by step?</h2>
<ol>
<li><strong>Pick one service.</strong> Facials, permanent make-up, hair removal and nails in one ad speak to nobody. One service per ad.</li>
<li><strong>Choose the objective</strong> from the table above; messages suit most salons.</li>
<li><strong>Target a radius around the salon.</strong> In Ads Manager you can drop a pin on your address and set a radius. Meta's documentation allows a radius of 1 to 80 kilometres around an address (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). For a city salon, a few kilometres is usually enough.</li>
<li><strong>Check the age setting.</strong> If you promote cosmetic procedures or weight loss services, set the minimum age to 18 (more below).</li>
<li><strong>Show your real salon.</strong> A short video of the space, the team and how the treatment is done builds more trust than stock images.</li>
<li><strong>Put the service, duration and price (or a starting price) in the copy.</strong> Hiding the price fills your inbox with “how much?” messages that never reply again.</li>
<li><strong>Set up saved replies and answer fast.</strong> Ready answers for price, address and availability speed up the first reply, and conversations that become bookings are usually the ones answered quickly.</li>
</ol>
<h2>What Facebook ad ideas work for beauty salons, hair salons and spas?</h2>
<p>Even inside one salon, hair, nails, skin care and spa treatments are bought differently. People choosing a haircut want to see the price and the team, nail clients pick a design, and skin care clients want to know how the treatment works. We match the ad idea to that decision:</p>
<table>
<thead><tr><th>Service</th><th>What the ad shows</th><th>Format we suggest</th></tr></thead>
<tbody>
<tr><td>Hair salon (cuts, colour, blow-dry)</td><td>The team, the salon and a short clip of the work; the price or a starting price</td><td>Vertical short video + WhatsApp/Instagram messages</td></tr>
<tr><td>Nails and manicures</td><td>Different designs, what each package includes, hygiene routine</td><td>Carousel: one design or package per card</td></tr>
<tr><td>Skin care</td><td>The treatment steps, how long it takes and who it suits</td><td>Video + messages objective</td></tr>
<tr><td>Spa and massage</td><td>The space, package contents, gift voucher options</td><td>Image or carousel, ahead of special occasions</td></tr>
</tbody>
</table>
<p>If you promote several services or packages, the carousel format helps: each card shows its own image or video. Meta's documentation says a carousel needs at least two cards for most objectives (<a href="https://developers.facebook.com/documentation/ads-commerce/instagram/ads-api/guides/carousel-ads" target="_blank" rel="noopener">Meta for Developers</a>). Still, give each card one service; listing five treatments on one card breaks the one-service rule.</p>
<p>One of the most efficient audiences for a salon is people who already know you: those who engaged with your Instagram account, messaged without booking, or visited your price page. A separate ad reminding them of open slots or new prices usually means a shorter decision than a cold audience. We cover the setup in [[post:yeniden-hedefleme|how to set up retargeting on Meta]].</p>
<h2>Who should Facebook ads for beauty salons target?</h2>
<p>We think about targeting for beauty salon ads in three layers: location around the salon, the age floor, and Meta's automatic audience expansion (Advantage+ audience). Meta's documentation says that with Advantage+ audience on, location, minimum age, language and custom audience exclusions stay as non-negotiable constraints, and the system only expands the audience within them (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). So the radius around your salon and an 18+ age floor are kept, while other choices such as interests or gender don't work as hard limits.</p>
<p>The same documentation says that with Advantage+ audience on, the maximum age is fixed at 65 and the minimum age can only be set between 18 and 25 (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>). If you truly must limit a service to a narrow age range, you'd need to turn Advantage+ audience off and use the original audience options; most salons don't need to.</p>
<table>
<thead><tr><th>Setting</th><th>What we suggest</th><th>Why</th></tr></thead>
<tbody>
<tr><td>Location</td><td>A radius of a few kilometres around the salon address</td><td>Kept as a hard limit even with Advantage+ audience on</td></tr>
<tr><td>Age</td><td>18+ for cosmetic procedures and weight loss; broad for other services</td><td>Meta's 18+ rule; with Advantage+ on, the minimum age can be 18–25</td></tr>
<tr><td>Gender</td><td>Say who the service is for in the image and copy</td><td>With Advantage+ on, gender isn't a hard limit; the ad itself attracts the right people</td></tr>
<tr><td>Interests</td><td>Add a few interests such as beauty, skin care or hair care as suggestions</td><td>Tells Meta who you're looking for; stacking layers on a small local audience shrinks reach for no reason</td></tr>
<tr><td>Exclusions</td><td>Recent clients who already booked (a custom audience)</td><td>Stops budget going to people who are already coming in</td></tr>
</tbody>
</table>
<p>Check old saved audiences too. MediaPost reported that Meta combined some detailed targeting options and said ad sets using unavailable options would stop delivering from 15 January 2026 (<a href="https://www.mediapost.com/publications/article/408262/meta-further-consolidates-ad-targeting-options" target="_blank" rel="noopener">MediaPost</a>). An ad built on a saved audience nobody has touched in months may not deliver for that reason.</p>
<h3>Example: audience settings for a facial ad</h3>
<ol>
<li><strong>Location:</strong> drop a pin on the salon address and set a radius of a few kilometres.</li>
<li><strong>Age:</strong> keep the floor at 18 if the service isn't a cosmetic procedure; never go below 18 for cosmetic procedures.</li>
<li><strong>Advantage+ audience:</strong> leave it on and add an interest such as “skin care” as an audience suggestion.</li>
<li><strong>Exclusions:</strong> exclude a custom audience of clients who booked in the last 30 days.</li>
<li><strong>A separate ad set for warm audiences:</strong> if your client list is big enough, [[post:benzer-kitle|build a lookalike audience from it]] and test it in its own ad set.</li>
</ol>
<h2>What doesn't Meta allow in beauty and cosmetic ads?</h2>
<p>Under Meta's Advertising Standards, ads for cosmetic surgery and procedures, weight loss products and services, and supplements must be targeted to people 18 or older (<a href="https://transparency.meta.com/policies/ad-standards/content-specific-restrictions/cosmetic-procedures-and-wellness" target="_blank" rel="noopener">Meta Advertising Standards</a>). Leave the minimum age below 18 and the ad can be rejected.</p>
<p>The second rule is about images. Meta says ads for health or appearance-related products must not imply or try to generate negative self-perception. Its non-compliant examples include before-and-after weight loss images, skin lightening, close-ups of wrinkles and a zoomed-in shot of abs (<a href="https://transparency.meta.com/policies/ad-standards/objectionable-content/personal-health-and-appearance" target="_blank" rel="noopener">Meta Advertising Standards</a>). The same page says cosmetics and non-permanent beauty products such as hair extensions are outside this policy's scope.</p>
<p>In practice, we:</p>
<ul>
<li>Show the treatment, the salon and a relaxed experience instead of before-and-after comparisons.</li>
<li>Describe what the service is and how it's done instead of questions aimed at someone's looks, like “Embarrassed by your wrinkles?”.</li>
<li>Skip close-ups that focus on flaws.</li>
</ul>
<p>If your ad was rejected, or approved but not delivering, work through [[post:gosterilmiyor|why an active ad isn't delivering]].</p>
<h2>What rules apply to salon ads in Turkey?</h2>
<p>Turkey's Ministry of Trade announced that amendments to the Commercial Advertising and Unfair Commercial Practices Regulation were published in the Official Gazette on 1 July 2026 (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-tarafindan-ticari-reklam-ve-haksiz-ticari-uygulamalar-yonetmeliginde-yapilan-degisikliklerle-tuketicilerin-aldatici-reklam-ve-ticari-uygulamalara-karsi-korunmasi-guclendiriliyor" target="_blank" rel="noopener">Turkish Ministry of Trade</a>). According to the Ministry, the points that matter most for salons are:</p>
<ul>
<li><strong>Discount ads:</strong> for services, the reference “before” price is the price charged just before the discounted price. If an ad says “was 2,000, now 1,000”, that old price must actually have been charged.</li>
<li><strong>Influencer collaborations:</strong> posts made in return for earnings, discounted products or services, or event participation must be labelled “reklam” (ad) or “tanıtım” (promotion). A free treatment in exchange for a post counts.</li>
<li><strong>AI-generated people:</strong> ads where an AI-made digital copy of a real person appears to have tried or recommends a service are banned.</li>
<li><strong>Customer reviews:</strong> reviews taken from channels where the purchase can't be verified can't be published in ads.</li>
</ul>
<p>Medical procedures such as Botox and fillers aren't salon services and fall under health regulations. Don't hint in your ads at treatments your salon doesn't provide, and get legal advice before advertising a service you're unsure about.</p>
<h2>Why don't beauty salon ads bring bookings?</h2>
<ul>
<li>The location is open to the whole city, so enquiries come from people far from the salon.</li>
<li>The campaign is optimized for views or engagement rather than messages.</li>
<li>The service, duration and price are missing from the ad.</li>
<li>Replies come hours later.</li>
</ul>
<p>If your ad gets impressions but nobody writes, go through [[post:mesaj-gelmiyor|why an ad gets impressions but no messages]] step by step.</p>
<h2>How should you set the budget?</h2>
<p>There's no single right budget for a salon; cost depends on the area, the service and local competition. We start each service with a tight radius and two or three creatives, then move budget to the ad that brings messages after a few days. Spreading budget across many services at once means none of them collects enough data. We show how to work a budget back from what an enquiry is worth in [[post:reklam-butcesi|how much to spend on Meta ads]]. For retailers with one or more branches, we cover a similar local setup in our [[post:magaza|guide to Facebook ads for retail stores]].</p>
<h2>How can we help?</h2>
<p>If you'd like to plan campaigns for your salon together, see our [[services|Meta ads management for beauty and wellness businesses]]. If you'd rather run the ads yourself, our [[training|live Meta ads training]] walks you through the setup on your own account with an instructor.</p>
""",
    "faq": [
      ("Are Facebook or Instagram ads better for a beauty salon?", "Both run from one campaign in Meta Ads Manager. Leaving placements automatic and checking which platform brings messages in the reports is better than picking one up front."),
      ("Can beauty salon ads use before-and-after photos?", "Meta lists before-and-after weight loss images, close-ups of wrinkles and skin lightening among non-compliant examples. To lower the risk of rejection, show the treatment and the salon instead."),
      ("Can cosmetic procedure ads be shown to people under 18?", "No. Meta's Advertising Standards say ads for cosmetic procedures and weight loss products or services must be targeted to people 18 or older."),
      ("How wide should the location be for a salon ad?", "Most clients live or work near the salon. Meta allows a radius of 1 to 80 kilometres around an address; for a city salon we suggest starting with a few kilometres."),
      ("Do hair salon and nail salon Facebook ads work the same way?", "The setup is the same: a messages objective, a tight radius around the salon and one service per ad. What changes is the content; a team and process video suits a hair salon, a carousel of designs suits nails, and the treatment steps suit skin care."),
      ("Should Advantage+ audience stay on for beauty salon ads?", "For most salons, yes. Meta's documentation says location, minimum age, language and custom audience exclusions stay as hard limits with Advantage+ audience on, so your radius and 18+ floor don't change. Turn it off only if you must limit a narrow age range, because the maximum age is fixed at 65 while it's on."),
      ("Should Facebook ads for beauty salons only target women?", "With Advantage+ audience on, gender isn't a hard limit. Saying clearly in the image and copy who the service is for is a more reliable way to attract the right people."),
      ("Who should a beauty salon retarget on Facebook and Instagram?", "People who engaged with your Instagram account, messaged without booking, or visited your website are your warmest audiences. A separate ad reminding them of open slots or new prices is a good place to start."),
    ],
  },
},
{
  "key": "donusum-api",
  "date": "2026-12-01",
  "minutes": 7,
  "cat": ("E-Ticaret", "E-Commerce"),
  "related": ["yeniden-hedefleme", "one-cikar", "mesaj-gelmiyor"],
  "tr": {
    "slug": "meta-donusum-api-nedir",
    "title": "Meta Dönüşüm API nedir? Piksel ile farkı ve kurulumu",
    "desc": "Meta Dönüşüm API nedir, Meta Pikseli ile farkı ne? E-ticaret siteleri için kurulum seçenekleri, tekilleştirme, etkinlik eşleşme kalitesi ve kontrol listesi.",
    "answer": "Meta Dönüşüm API (Conversions API), satın alma ve sepete ekleme gibi etkinlikleri tarayıcı yerine sunucunuzdan, uygulamanızdan ya da CRM'inizden Meta'ya gönderen bir bağlantıdır. Pikselin yerine geçmez; Meta, aynı etkinlikleri hem piksel hem Dönüşüm API ile göndermenizi ve çift sayımı event_id ile önlemenizi öneriyor.",
    "body": """
<p>E-ticaret reklamlarında en sık duyduğumuz şikâyet şu: “Mağazada satış var ama Reklam Yöneticisi'nde görünmüyor.” Bu farkın bir kısmı ölçümden gelir. Meta Pikseli ziyaretçinin tarayıcısında çalışır; tarayıcı ayarları, reklam engelleyiciler ya da yarıda kalan sayfa yüklemeleri bazı etkinliklerin Meta'ya hiç ulaşmamasına yol açabilir. Dönüşüm API bu açığı kapatmak için var. Bu yazıda ne olduğunu, pikselden farkını ve nasıl kurulduğunu sade bir dille anlatıyoruz.</p>
<h2>Meta Dönüşüm API nedir?</h2>
<p>Meta'nın geliştirici dokümanına göre Dönüşüm API; web sitesi, uygulama, işletme mesajlaşması ve çevrim dışı (mağaza içi) etkinliklerini reklamverenin sunucusundan, web sitesi altyapısından, mobil uygulamasından ya da CRM'inden Meta'ya bağlar. Bu yolla gönderilen etkinlikler, pikselle gönderilenler gibi işlenir ve reklam ölçümü ile optimizasyonunda kullanılır (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Kısacası piksel “ziyaretçinin tarayıcısı Meta'ya haber veriyor”, Dönüşüm API ise “sitenizin sunucusu Meta'ya haber veriyor” demektir.</p>
<h2>Piksel ile Dönüşüm API arasındaki fark nedir?</h2>
<table>
<thead><tr><th></th><th>Meta Pikseli</th><th>Dönüşüm API</th></tr></thead>
<tbody>
<tr><td>Nerede çalışır?</td><td>Ziyaretçinin tarayıcısında</td><td>Sunucunuzda, uygulamanızda veya CRM'de</td></tr>
<tr><td>Hangi etkinlikler?</td><td>Web sitesi etkinlikleri</td><td>Web, uygulama, mesajlaşma ve çevrim dışı etkinlikler</td></tr>
<tr><td>Kurulum</td><td>Kod veya altyapı eklentisi</td><td>Altyapı entegrasyonu, Gateway ya da doğrudan entegrasyon</td></tr>
<tr><td>Tarayıcıdan etkilenir mi?</td><td>Evet</td><td>Etkinlik sunucudan gittiği için daha az</td></tr>
</tbody>
</table>
<p>Önemli nokta şu: biri ötekinin alternatifi değil. Meta, Dönüşüm API'yi pikselle birlikte kullanmanızı ve aynı etkinlikleri iki araçla da paylaşmanızı öneriyor; buna “yedekli kurulum” diyor (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices" target="_blank" rel="noopener">Meta for Developers, en iyi uygulamalar</a>).</p>
<h2>Dönüşüm API neden önemli?</h2>
<p>Reklamın neyi getirdiğini göremezseniz bütçeyi doğru reklama kaydıramazsınız. Meta'nın dokümanına göre yalnızca bir Meta hesabıyla eşleştirilebilen etkinlikler reklam atfı ve teslimat optimizasyonu için kullanılabiliyor; eşleşme kalitesi ne kadar yüksekse o kadar iyi. Satın alma hedefli bir kampanyada Meta'nın daha fazla gerçek satış görmesi, algoritmanın benzer alıcıları bulmasına yardım eder. “Öne Çıkar” yerine Reklam Yöneticisi'ni seçmenin en büyük sebeplerinden biri de bu ölçüm gücüdür; farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</p>
<h2>Dönüşüm API nasıl kurulur?</h2>
<p>Meta, entegrasyon yöntemlerinin emek, maliyet ve sunduğu özellikler bakımından farklılaştığını belirtiyor (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/get-started" target="_blank" rel="noopener">Meta for Developers, başlangıç</a>). Pratikte üç yol var:</p>
<ul>
<li><strong>Altyapı entegrasyonu:</strong> Kullandığınız e-ticaret altyapısının resmî Meta entegrasyonu varsa en kolay yol genellikle budur.</li>
<li><strong>Dönüşüm API Gateway:</strong> Olaylar Yöneticisi'nden başlatılır, kendi AWS hesabınızda barındırılır; Meta kurulumun yaklaşık 30–40 dakika sürdüğünü, verinin ise 5 dakika ile 2 saat içinde görünmeye başladığını belirtiyor (<a href="https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway/setup" target="_blank" rel="noopener">Meta for Developers, Gateway kurulumu</a>).</li>
<li><strong>Doğrudan entegrasyon:</strong> Yazılımcınız etkinlikleri sunucudan API ile gönderir; en esnek ama en çok emek isteyen yoldur.</li>
</ul>
<p>Hangi yolu seçerseniz seçin, temel adımlar aynıdır:</p>
<ol>
<li><strong>Piksel kimliğinizi bulun.</strong> Meta'ya göre sitenizde zaten bir piksel varsa tarayıcı ve sunucu etkinlikleri için aynı piksel kimliğini kullanmalısınız.</li>
<li><strong>Erişim jetonu oluşturun.</strong> Olaylar Yöneticisi'nde pikseli seçip Ayarlar sekmesindeki Dönüşüm API bölümünden jeton oluşturulur; bu seçeneği işletmede geliştirici yetkisi olan kullanıcılar görür.</li>
<li><strong>Önemli etkinlikleri seçin.</strong> E-ticarette genellikle ürün görüntüleme, sepete ekleme, ödeme başlatma ve satın alma yeterlidir. Satın alma etkinliğinde tutar ve para birimini mutlaka gönderin.</li>
<li><strong>Müşteri bilgisi parametrelerini ekleyin.</strong> E-posta, telefon, ad-soyad, IP adresi ve tarayıcı çerezleri (fbp, fbc) eşleşmeyi güçlendirir. Meta, Business SDK kullanmıyorsanız bu bilgileri göndermeden önce hash'lemenizi öneriyor. Kişisel veri paylaşımında KVKK yükümlülüklerinizi ve aydınlatma metninizi ayrıca gözden geçirin.</li>
<li><strong>Tekilleştirmeyi kurun.</strong> Aynı satın alma hem pikselden hem sunucudan gidiyorsa iki kez sayılmaması gerekir (aşağıda anlattık).</li>
<li><strong>Test edin.</strong> Olaylar Yöneticisi'ndeki Test Etkinlikleri aracıyla bir deneme siparişi verip etkinliklerin geldiğini kontrol edin.</li>
</ol>
<h2>Aynı satış iki kez sayılır mı? Tekilleştirme nasıl çalışır?</h2>
<p>Doğru kurulmazsa evet. Meta'nın önerdiği yöntemde pikseldeki etkinlik adı ile sunucudaki <code>event_name</code> aynı, pikseldeki <code>eventID</code> ile sunucudaki <code>event_id</code> de aynı olmalıdır. Aynı piksel için aynı etkinlik adı ve kimlikle 48 saat içinde gelen sonraki etkinlikler atılır (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events" target="_blank" rel="noopener">Meta for Developers, tekilleştirme</a>). Pratikte sipariş numarasını event_id olarak kullanmak işi kolaylaştırır.</p>
<h2>Kurulumun doğru çalıştığını nasıl anlarsınız?</h2>
<ul>
<li><strong>Olaylar Yöneticisi'ne bakın:</strong> Meta'ya göre gönderilen etkinlikler yaklaşık 20 dakika içinde genel bakış ekranında doğrulanabilir.</li>
<li><strong>Etkinlik eşleşme kalitesini izleyin:</strong> 1 ile 10 arasında puanlanır; Meta 6,0 ve üzerini hedeflemenizi öneriyor. Bu puan şu an yalnızca web etkinlikleri için gösteriliyor (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/verifying-setup" target="_blank" rel="noopener">Meta for Developers, kurulumu doğrulama</a>).</li>
<li><strong>Tekilleştirme sekmesini kontrol edin:</strong> Etkinlik ayrıntılarında tekilleştirilen etkinlik oranını ve tekilleştirme anahtarı kullanım oranını görürsünüz.</li>
<li><strong>Güncelliğe dikkat edin:</strong> Etkinlikleri gerçek zamanlı ya da gerçek zamana yakın gönderin; saatlerce bekleyen toplu gönderimler optimizasyonu zayıflatır.</li>
</ul>
<h2>Dönüşüm API her sorunu çözer mi?</h2>
<p>Hayır. Dönüşüm API ölçümü güçlendirir ama zayıf bir teklifi ya da yanlış kampanya hedefini düzeltmez. Reklamınız gösterim alıp sonuç getirmiyorsa önce [[post:mesaj-gelmiyor|gösterim alıp sonuç getirmeyen reklamların 5 sebebini]] kontrol edin. Ölçüm altyapısı oturduktan sonra [[post:katalog|Meta katalog reklamları]], [[post:yeniden-hedefleme|Meta'da yeniden hedefleme]] ve [[post:roas|ROAS hesabı ve başa baş ROAS takibi]] anlam kazanır.</p>
<h2>Nasıl destek alabilirsiniz?</h2>
<p>Piksel, Dönüşüm API ve katalog kurulumunu reklam yönetimiyle birlikte ele aldığımız [[services|e-ticaret büyüme hizmetimize]] bakabilirsiniz. Olaylar Yöneticisi'ni kendiniz okumayı öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kendi hesabınız üzerinde birlikte çalışıyoruz.</p>
""",
    "faq": [
      ("Dönüşüm API pikselin yerine geçer mi?", "Hayır. Meta, Dönüşüm API'yi pikselle birlikte kullanmanızı ve aynı etkinlikleri iki araçla da göndermenizi öneriyor. Çift sayımı önlemek için event_id ile tekilleştirme kurulmalıdır."),
      ("Dönüşüm API kurmak için yazılımcı gerekir mi?", "Altyapınızın resmî Meta entegrasyonu varsa çoğu zaman gerekmez. Doğrudan entegrasyon için yazılımcı, Gateway için ise AWS hesabına erişim gerekir."),
      ("Tekilleştirme için hangi bilgiler eşleşmeli?", "Meta'nın önerdiği yöntemde pikseldeki etkinlik adı ve eventID ile sunucudaki event_name ve event_id aynı olmalıdır. Aynı etkinlik 48 saat içinde ikinci kez gelirse atılır."),
      ("Etkinlik eşleşme kalitesi kaç olmalı?", "Meta, 1–10 arasındaki bu puanda 6,0 ve üzerini hedeflemenizi öneriyor. Puanı yükseltmenin yolu e-posta, telefon ve çerez gibi müşteri bilgisi parametrelerini eksiksiz göndermektir."),
    ],
  },
  "en": {
    "slug": "meta-conversions-api-vs-pixel",
    "title": "Meta Conversions API vs Pixel: what it is and how to set up",
    "desc": "What is the Meta Conversions API and how is it different from the Meta Pixel? Setup options, deduplication, Event Match Quality and a checklist for stores.",
    "answer": "The Meta Conversions API sends events such as purchases and add-to-carts to Meta from your server, app or CRM instead of the visitor's browser. It doesn't replace the Pixel: Meta recommends sending the same events through both and deduplicating them with a shared event_id.",
    "body": """
<p>The complaint we hear most from online stores: “We're getting orders, but Ads Manager doesn't show them.” Part of that gap is measurement. The Meta Pixel runs in the visitor's browser, so browser settings, ad blockers or pages that never finish loading can stop some events from ever reaching Meta. The Conversions API exists to close that gap. Here's what it is, how it differs from the Pixel and how to set it up.</p>
<h2>What is the Meta Conversions API?</h2>
<p>According to Meta's developer documentation, the Conversions API connects website, app, business messaging and offline events from an advertiser's server, website platform, mobile app or CRM to Meta. Those events are processed like Pixel events and used for ad measurement and optimization (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api" target="_blank" rel="noopener">Meta for Developers</a>).</p>
<p>Put simply: with the Pixel, the shopper's browser tells Meta what happened; with the Conversions API, your store's server does.</p>
<h2>Conversions API vs Pixel: what's the difference?</h2>
<table>
<thead><tr><th></th><th>Meta Pixel</th><th>Conversions API</th></tr></thead>
<tbody>
<tr><td>Where it runs</td><td>The visitor's browser</td><td>Your server, app or CRM</td></tr>
<tr><td>Events</td><td>Website events</td><td>Web, app, messaging and offline events</td></tr>
<tr><td>Setup</td><td>Code snippet or platform plugin</td><td>Platform integration, Gateway or direct integration</td></tr>
<tr><td>Affected by the browser?</td><td>Yes</td><td>Less, since events come from the server</td></tr>
</tbody>
</table>
<p>The key point: it's not either-or. Meta recommends using the Conversions API in addition to the Pixel and sharing the same events through both — what it calls a “redundant setup” (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/best-practices" target="_blank" rel="noopener">Meta for Developers, best practices</a>).</p>
<h2>Why does the Conversions API matter for your ads?</h2>
<p>If you can't see what an ad brings in, you can't move budget to the ads that work. Meta's documentation says only events matched to a Meta account can be used for attribution and delivery optimization, and the higher the match quality, the better. On a purchase campaign, Meta seeing more real sales helps it find more people like your buyers. That measurement power is also one of the main reasons to choose Ads Manager over the Boost button — see our [[post:one-cikar|Boost vs Ads Manager comparison]].</p>
<h2>How do you set up the Conversions API?</h2>
<p>Meta notes that integration methods vary by level of effort, cost and the features they enable (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/get-started" target="_blank" rel="noopener">Meta for Developers, get started</a>). In practice there are three routes:</p>
<ul>
<li><strong>Platform integration:</strong> if your e-commerce platform has an official Meta integration, this is usually the easiest path.</li>
<li><strong>Conversions API Gateway:</strong> started from Events Manager and hosted in your own AWS account. Meta says setup takes about 30–40 minutes and data can take 5 minutes to 2 hours to appear (<a href="https://developers.facebook.com/documentation/ads-commerce/gateway-products/conversions-api-gateway/setup" target="_blank" rel="noopener">Meta for Developers, Gateway setup</a>).</li>
<li><strong>Direct integration:</strong> your developer sends events from the server through the API — the most flexible route, and the most work.</li>
</ul>
<p>Whichever route you take, the core steps are the same:</p>
<ol>
<li><strong>Find your Pixel ID.</strong> Meta says that if your site already has a Pixel, use the same Pixel ID for browser and server events.</li>
<li><strong>Generate an access token.</strong> In Events Manager, select the Pixel and generate a token under Conversions API in the Settings tab; only users with developer privileges for the business see this option.</li>
<li><strong>Pick the events that matter.</strong> For most stores that's ViewContent, AddToCart, InitiateCheckout and Purchase. Always send value and currency with Purchase.</li>
<li><strong>Add customer information parameters.</strong> Email, phone, name, IP address and the fbp and fbc cookies improve matching. Meta recommends hashing this data before sending if you don't use its Business SDK. Check your privacy notice and data-protection obligations too.</li>
<li><strong>Set up deduplication</strong> so a purchase sent by both the Pixel and the server isn't counted twice (see below).</li>
<li><strong>Test it.</strong> Place a test order and confirm the events arrive in the Test Events tool in Events Manager.</li>
</ol>
<h2>Will the same sale be counted twice? How deduplication works</h2>
<p>It can be, if you skip this step. With Meta's recommended method, the Pixel event name must match the server's <code>event_name</code> and the Pixel's <code>eventID</code> must match the server's <code>event_id</code>. Later events with the same name and ID for the same Pixel within 48 hours are discarded (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/deduplicate-pixel-and-server-events" target="_blank" rel="noopener">Meta for Developers, deduplication</a>). Using the order number as the event_id keeps it simple.</p>
<h2>How do you know your setup is working?</h2>
<ul>
<li><strong>Check Events Manager:</strong> Meta says events should be verifiable on the overview screen within about 20 minutes of being sent.</li>
<li><strong>Watch Event Match Quality:</strong> it's scored from 1 to 10 and Meta suggests aiming for 6.0 or higher. It's currently available for web events only (<a href="https://developers.facebook.com/docs/marketing-api/conversions-api/verifying-setup" target="_blank" rel="noopener">Meta for Developers, verifying setup</a>).</li>
<li><strong>Open the deduplication tab:</strong> event details show the rate of events deduplicated and the rate of deduplication key usage.</li>
<li><strong>Mind freshness:</strong> send events in real time or close to it; batches that sit for hours weaken optimization.</li>
</ul>
<h2>Does the Conversions API fix everything?</h2>
<p>No. It strengthens measurement, but it won't fix a weak offer or the wrong campaign objective. If your ad gets impressions but no results, first work through [[post:mesaj-gelmiyor|8 reasons an ad gets impressions but no messages]]. Once tracking is solid, [[post:katalog|Meta catalog ads]], [[post:yeniden-hedefleme|retargeting on Facebook and Instagram]] and [[post:roas|tracking ROAS against your break-even point]] start to pay off.</p>
<h2>How can we help?</h2>
<p>Our [[services|e-commerce growth service]] covers Pixel, Conversions API and catalog setup together with ad management. If you'd rather learn to read Events Manager yourself, our [[training|live Meta ads training]] works through it on your own account.</p>
""",
    "faq": [
      ("Does the Conversions API replace the Meta Pixel?", "No. Meta recommends using the Conversions API alongside the Pixel and sending the same events through both, with event_id deduplication to avoid double counting."),
      ("Do I need a developer to set up the Conversions API?", "Often not, if your platform has an official Meta integration. A direct integration needs a developer, and the Gateway needs access to an AWS account."),
      ("What has to match for deduplication?", "With Meta's recommended method, the Pixel event name and eventID must match the server's event_name and event_id. A duplicate received within 48 hours is discarded."),
      ("What is a good Event Match Quality score?", "Meta suggests aiming for 6.0 or higher on its 1–10 scale. Sending complete customer information such as email, phone and cookie values is the main way to raise it."),
    ],
  },
},
{
  "key": "emlak",
  "date": "2026-11-30",
  "updated": "2026-12-15",
  "minutes": 8,
  "cat": ("Gayrimenkul", "Real Estate"),
  "related": ["mesaj-gelmiyor", "one-cikar", "gosterilmiyor"],
  "tr": {
    "slug": "emlak-reklami-nasil-yapilir",
    "title": "Emlak reklamları nasıl yapılır? Örneklerle Meta rehberi",
    "desc": "Emlak reklamları nasıl yapılır? Facebook ve İnstagram'da hedef kitle, kampanya kurulumu, örnek reklam metinleri ve 2026 EİDS sosyal medya ilan kuralları.",
    "answer": "Emlak reklamını Meta Reklam Yöneticisi'nde mesaj ya da potansiyel müşteri hedefiyle kurun, konumu portföyün bulunduğu bölge ve alıcının yaşadığı yerle sınırlayın, reklamda gerçek fotoğraf, fiyat, yetki belgesi numaranız ve EİDS doğrulamalı ilan bağlantınızı kullanın. Avrupa'daki alıcıları hedefliyorsanız Meta, reklamı Konut Özel Reklam Kategorisi'nde beyan etmenizi ister; bu durumda yaş, cinsiyet ve benzer kitle seçenekleri kısıtlanır.",
    "body": """
<p>Gayrimenkul danışmanlarının ve emlak ofislerinin çoğu reklama portföy fotoğraflarını “Öne Çıkar” ile yayarak başlar. Birkaç beğeni gelir, ama ciddi alıcıdan mesaj gelmez. Emlak reklamında sonucu belirleyen şey bütçeden önce kurgudur: doğru hedef, doğru bölge, güven veren ilan metni ve hızlı dönüş. Bu yazıda Meta'da (Facebook ve İnstagram) emlak reklamını nasıl kurduğumuzu ve Türkiye'de nelere dikkat etmeniz gerektiğini anlatıyoruz.</p>
<h2>Emlak reklamı için hangi kampanya hedefi seçilmeli?</h2>
<p>Reklamdan ne beklediğinize göre seçin. Alıcı veya kiracıyla hemen konuşmak istiyorsanız <strong>Etkileşim</strong> hedefinde [[post:whatsapp-reklami|WhatsApp reklamıyla]] ya da Messenger'dan mesaj almayı, daha fazla bilgi toplayıp sonra aramak istiyorsanız <strong>Potansiyel Müşteri</strong> hedefinde form reklamını kullanın. Yeni bir projeyi bölgede tanıtmak için Bilinirlik hedefi de işe yarar; ama tek başına talep getirmesini beklemeyin. “Öne Çıkar” butonunun neden sınırlı kaldığını [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</p>
<table>
<thead><tr><th>Amacınız</th><th>Kampanya hedefi</th><th>Ne beklemeli?</th></tr></thead>
<tbody>
<tr><td>Hemen konuşmak</td><td>Etkileşim (mesaj)</td><td>WhatsApp/Messenger'dan soru; hızlı cevap gerekir</td></tr>
<tr><td>Alıcı bilgisi toplamak</td><td>Potansiyel müşteri (form)</td><td>Ad, telefon, bütçe ve zamanlama bilgisi</td></tr>
<tr><td>Yeni projeyi tanıtmak</td><td>Bilinirlik veya trafik</td><td>Erişim ve site ziyareti; talep daha sonra gelir</td></tr>
</tbody>
</table>
<h2>Emlak reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Tek bir portföy ya da proje seçin.</strong> Aynı reklamda kiralık daire, satılık arsa ve dükkân bir arada olursa kimse kendini muhatap hissetmez.</li>
<li><strong>Hedefi belirleyin.</strong> Yukarıdaki tabloya göre mesaj ya da form hedefini seçin.</li>
<li><strong>Özel Reklam Kategorisini kontrol edin.</strong> Kampanyayı oluştururken Avrupa'yı hedefliyorsanız “Konut” kategorisini işaretleyin (aşağıda ayrıntılı anlattık).</li>
<li><strong>Konumu daraltın.</strong> Satılık bir daire için portföyün bulunduğu ilçe ve alıcıların yaşadığı yakın ilçeler genellikle yeterlidir. Yatırımlık projelerde alıcının bulunduğu şehirleri ayrıca ekleyin.</li>
<li><strong>Gerçek görsel ve kısa video kullanın.</strong> Gün ışığında çekilmiş oda fotoğrafları, kat planı ve çevre görüntüsü, stok görsellerden çok daha fazla güven verir.</li>
<li><strong>Metne fiyat, metrekare, oda sayısı, yetki belgesi numaranızı ve EİDS doğrulamalı ilan bağlantısını yazın.</strong> Fiyatı gizlemek, “fiyat nedir?” diye yazıp bir daha dönmeyen kişilerle mesaj kutunuzu doldurur.</li>
<li><strong>Formu kısa tutun, bir eleme sorusu ekleyin.</strong> “Ne zaman taşınmayı düşünüyorsunuz?” ya da “Bütçe aralığınız?” gibi tek bir soru, ciddi alıcıyı ayırmanıza yardım eder; form kurulumunun ayrıntılarını [[post:form-reklami|Meta form reklamı rehberimizde]] bulabilirsiniz.</li>
<li><strong>İlk saatte dönün.</strong> Gelen mesaj ve formlara hızlı cevap vermek, reklamın kendisi kadar önemlidir.</li>
</ol>
<h2>Emlak reklamlarında hedef kitle nasıl seçilir?</h2>
<p>Emlakta hedef kitleyi belirleyen ilk şey ilgi alanı değil, portföyün kime hitap ettiğidir. Aynı ilçedeki kiralık bir daire ile yatırımlık bir arsanın alıcısı farklı yerde yaşar ve farklı bir mesaja cevap verir. Biz kitleyi portföy türüne göre şöyle kuruyoruz:</p>
<table>
<thead><tr><th>Portföy</th><th>Konum</th><th>Reklamda öne çıkan bilgi</th></tr></thead>
<tbody>
<tr><td>Kiralık daire</td><td>Dairenin ilçesi ve işe gidiş geliş mesafesindeki ilçeler</td><td>Kira, ulaşım, taşınma tarihi</td></tr>
<tr><td>Satılık daire (oturum)</td><td>Aynı ilçe ve komşu ilçeler</td><td>Fiyat, oda sayısı, okul ve ulaşım</td></tr>
<tr><td>Arsa ve yatırımlık proje</td><td>Taşınmazın bulunduğu yer değil, alıcının yaşadığı şehirler</td><td>Fiyat, imar durumu, tapu bilgisi</td></tr>
<tr><td>Yurt dışındaki alıcı</td><td>Hedef ülke veya şehir, o dilde ayrı reklam seti</td><td>Fiyat, satın alma süreci, iletişim dili</td></tr>
</tbody>
</table>
<p>Konumu belirledikten sonra yaş ve ilgi alanını çok daraltmayın; küçük bir bölgede üst üste eklenen filtreler reklamın yayınlanmasını zorlaştırır. Portföyün fiyatı, fotoğrafı ve metni zaten doğru kişiyi ayırır. Yurt dışı hedeflemesinde ise aşağıdaki kategori kuralı devreye girer.</p>
<h2>Emlak reklam metni nasıl yazılır? Örnek metinler</h2>
<p>İyi bir emlak reklam metni dört soruya ilk satırlarda cevap verir: nerede, ne kadar büyük, kaç lira, nasıl ulaşırım? Aşağıdaki şablonlarda köşeli parantezleri kendi portföyünüzün doğru bilgileriyle doldurun:</p>
<ul>
<li><strong>Satılık daire:</strong> “[İlçe], [mahalle]'de satılık [oda sayısı] daire. [Net m²] m², [kat]. kat, [öne çıkan gerçek özellik]. Fiyat: [tutar] TL. Yerinde görmek için bize yazın. İlan: [doğrulanmış ilan bağlantısı]. [Ticari unvan], yetki belgesi no: [numara].”</li>
<li><strong>Kiralık daire:</strong> “[Metro/durak] yakınında kiralık [oda sayısı] daire. [Net m²] m², [tarih] itibarıyla boş. Kira: [tutar] TL. Randevu için WhatsApp'tan yazın. İlan: [doğrulanmış ilan bağlantısı]. Yetki belgesi no: [numara].”</li>
<li><strong>Portföy toplama (mal sahibine):</strong> “[İlçe]'de dairenizi satmayı mı düşünüyorsunuz? Bölgedeki portföyleri ve satış sürecini birlikte konuşalım. [Ticari unvan], yetki belgesi no: [numara].”</li>
</ul>
<p>“Son fırsat”, “kesin kazandırır” ya da “bölgenin en iyisi” gibi kanıtlayamayacağınız ifadelerden kaçının. Somut bilgi hem daha ciddi alıcı getirir hem de yanıltıcı reklam riskini azaltır.</p>
<h2>Konut Özel Reklam Kategorisi nedir, ne zaman gerekir?</h2>
<p>Meta, konut, iş ilanı ve kredi reklamlarını “Özel Reklam Kategorisi” olarak ayırır. Meta'nın geliştirici dokümanına göre ABD, Kanada ve Avrupa'yı hedefleyen konut reklamlarında bu kategorinin beyan edilmesi zorunludur; bu bölgelerin dışındaki ve onları hedeflemeyen işletmeler kısıtlamaları kendi tercihine göre uygulayabilir (<a href="https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category" target="_blank" rel="noopener">Meta for Developers</a>). Yani yalnızca Türkiye'deki alıcıya ulaşıyorsanız zorunlu değildir; ama Antalya ya da İstanbul'daki bir projeyi Almanya veya Hollanda'daki alıcılara tanıtıyorsanız kategoriyi işaretlemeniz gerekir.</p>
<p>Kategori seçildiğinde aynı dokümana göre şunlar değişir:</p>
<ul>
<li>Yaş aralığı genellikle 18–65+ olarak sabit kalır, cinsiyet seçilemez.</li>
<li>Konum seçimleri belirli bir yarıçap içermek zorundadır; posta koduyla hedefleme yapılamaz.</li>
<li>Korunan özelliklerle ilişkili ayrıntılı hedefleme seçenekleri ve ayrıntılı hedefleme hariç tutma kullanılamaz.</li>
<li>Benzer Hedef Kitleler (lookalike) kullanılamaz.</li>
</ul>
<p>Bu yüzden yurt dışı alıcıya yönelik reklamlarda kitleyi ilgi alanıyla daraltmak yerine görsel, dil ve mesajla doğru kişiyi çekmeye odaklanıyoruz.</p>
<h2>Türkiye'de emlak reklamında yasal olarak nelere dikkat etmelisiniz?</h2>
<p>Taşınmaz Ticareti Hakkında Yönetmelik'e göre yetki belgesi olmadan emlak işletmeciliği yapılamaz; Ticaret Bakanlığı'nın duyurusunda tüm ilanlarda yetki belgesi numarasına ve belgedeki ticari unvana yer verilmesi gerektiği, tüketiciyi yanıltıcı bilgiye yer verilemeyeceği ve kurallara uymayan işletmelere idari para cezası uygulanacağı belirtiliyor (<a href="https://ticaret.gov.tr/haberler/emlakcilik-faaliyetlerinde-yeni-duzen" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>). Sosyal medya reklamınız da bir ilan olduğu için yetki belgesi numaranızı reklam metnine ya da görsele eklemenizi öneriyoruz.</p>
<h3>EİDS sosyal medya emlak ilanlarını da kapsıyor mu?</h3>
<p>Evet. Elektronik İlan Doğrulama Sistemi (EİDS) kapsamında 1 Ocak 2025'ten itibaren ilan sitelerinde yetki doğrulaması yapılmadan ilan verilemiyor (<a href="https://ticaret.gov.tr/kurumsal-haberler/elektronik-ilan-dogrulama-sistemi-eids-yetki-dogrulama-uygulamasi-hayata-gecirildi" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>). Bakanlık, Haziran 2026 açıklamasında bu zorunluluğun İnstagram, Facebook ve WhatsApp'taki taşınmaz ilanlarını da kapsadığını belirtti (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-sosyal-medyadaki-sahte-ilanlara-gecit-vermiyor-eids-kurallarina-aykiri-paylasimlara-karsi-yaptirimlar-kararlilikla-uygulaniyor" target="_blank" rel="noopener">T.C. Ticaret Bakanlığı</a>).</p>
<p>Ekim 2026'da yayımlanan habere göre sosyal medyada fotoğraf, video ve açıklama kullanabilmek için şunlar gerekiyor (<a href="https://www.aa.com.tr/tr/ekonomi/sosyal-medyada-mevzuata-aykiri-tasinmaz-ve-tasit-ilani-veren-152-isletmeye-15-2-milyon-lira-ceza/4092385" target="_blank" rel="noopener">Anadolu Ajansı</a>):</p>
<ul>
<li>Paylaşımda EİDS üzerinden doğrulanmış ilan bağlantısının yer alması,</li>
<li>Görsel ve açıklamaların o doğrulanmış ilandaki taşınmaza ait olması,</li>
<li>İlan fiyatının mutlaka yazılması.</li>
</ul>
<p>Aynı haberde, kurallara aykırı taşınmaz ve taşıt ilanı paylaşan 152 işletmeye toplam 15,2 milyon lira ceza uygulandığı aktarılıyor. Bu kaynaklarda sponsorlu reklamlar için ayrı bir istisna görmedik; bu yüzden Meta reklamını da ilan gibi ele almanızı, yani doğrulanmış ilan bağlantısını ve fiyatı reklam metnine eklemenizi öneriyoruz. Kurallar 2026 içinde değiştiği için yayına çıkmadan önce güncel durumu il ticaret müdürlüğünüzden teyit edin.</p>
<h2>Emlak reklamı neden mesaj getirmez?</h2>
<ul>
<li>Konumun tüm şehre açık bırakılması ve uzak bölgelerden ilgisiz mesaj gelmesi.</li>
<li>Görüntüleme veya etkileşim için optimize edilmiş, mesaj ya da form hedefi olmayan kampanyalar.</li>
<li>Fiyatın, metrekarenin ve konumun reklamda yazmaması.</li>
<li>Gelen mesajlara saatler sonra dönülmesi.</li>
</ul>
<p>Reklamınız gösterim alıyor ama kimse yazmıyorsa [[post:mesaj-gelmiyor|gösterim alıp mesaj getirmeyen reklamların 5 sebebi]] yazımızdaki kontrolleri sırayla yapın. Reklam hiç yayına girmiyorsa önce [[post:gosterilmiyor|reklamın neden gösterilmediğini]] kontrol edin.</p>
<h2>Bütçeyi nasıl belirlemelisiniz?</h2>
<p>Emlakta tek bir doğru bütçe yok; maliyet bölgeye, portföy türüne ve rekabete göre değişir. Biz her portföy için dar bir kitle ve iki üç farklı görselle başlayıp birkaç gün sonra mesaj ya da form getiren reklama bütçe kaydırmayı tercih ediyoruz. Bütçeyi aynı anda çok sayıda portföye bölmek, hiçbirinin yeterli veri toplamamasına yol açar. Bir mesaj için en fazla ne ödeyebileceğinizi [[post:reklam-butcesi|Meta reklam bütçesi hesaplama rehberimizdeki]] yöntemle bulabilirsiniz. Salonun çevresine yarıçapla hedeflenen yerel reklamlarda benzer bir kurguyu [[post:guzellik|güzellik salonu reklamı nasıl yapılır]] yazımızda anlattık.</p>
<h2>Nasıl destek alabilirsiniz?</h2>
<p>Gayrimenkul ofisleri ve proje satış ekipleri için kampanyayı birlikte kurgulamak isterseniz [[services|gayrimenkul için Meta reklam yönetimi]] hizmetimize bakabilirsiniz. Reklamları kendiniz yönetmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kurulumu kendi hesabınız üzerinde eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Emlak reklamı için Facebook mu İnstagram mı daha iyi?", "İkisi de Meta Reklam Yöneticisi'nden tek kampanyayla yönetilir. Yerleşimleri otomatik bırakıp hangi platformdan mesaj ve form geldiğini raporlardan izlemek, baştan birini seçmekten daha sağlıklıdır."),
      ("Türkiye'de emlak reklamı için Özel Reklam Kategorisi seçmek zorunlu mu?", "Meta'nın dokümanına göre zorunluluk ABD, Kanada ve Avrupa'yı hedefleyen konut reklamları için geçerlidir. Yalnızca Türkiye'deki kişilere ulaşıyorsanız zorunlu değildir; Avrupa'daki alıcıları hedefliyorsanız kategoriyi seçmeniz gerekir."),
      ("Emlak reklamında yetki belgesi numarası yazmak gerekir mi?", "Ticaret Bakanlığı, tüm ilanlarda yetki belgesi numarasına yer verilmesi gerektiğini açıklamıştır. Sosyal medya reklamınızı da bir ilan olarak düşünüp numarayı metne ya da görsele eklemenizi öneriyoruz."),
      ("İnstagram ve Facebook'ta emlak ilanı paylaşmak için EİDS doğrulaması gerekir mi?", "Evet. Ticaret Bakanlığı, EİDS zorunluluğunun İnstagram, Facebook ve WhatsApp'taki taşınmaz ilanlarını da kapsadığını açıkladı. Fotoğraf, video ve açıklama kullanırken doğrulanmış ilan bağlantısını ve fiyatı da paylaşmanız gerekir."),
      ("Emlak reklamında mesaj mı form mu daha iyi?", "Hızlı konuşmak ve soruları anında cevaplamak istiyorsanız mesaj, alıcı bilgisini toplayıp sonra aramak istiyorsanız form daha uygundur. Formda tek bir eleme sorusu ciddi alıcıyı ayırmanıza yardım eder."),
    ],
  },
  "en": {
    "slug": "real-estate-facebook-ads",
    "title": "Facebook ads for real estate: targeting, setup, examples",
    "desc": "How to run Facebook ads for real estate: targeting by property type, campaign setup, ad copy examples, the Housing ad category and Turkey's 2026 rules.",
    "answer": "To run Facebook ads for real estate, set up the campaign in Meta Ads Manager with a messages or leads objective, keep the location tight around the property and where buyers live, and use real photos, the price and your license number in the ad. If you target buyers in the US, Canada or Europe, Meta requires you to declare the Housing special ad category, which locks age, gender and lookalike options.",
    "body": """
<p>Most agents and brokerages start with real estate ads by boosting listing photos. A few likes come in, but serious buyers don't message. What decides results in property advertising is the setup, not the budget: the right objective, the right area, an ad that builds trust and a fast reply. Here's how we set up real estate ads on Facebook and Instagram, with notes on the rules that apply when you sell property in Turkey.</p>
<h2>Which campaign objective should real estate ads use?</h2>
<p>Pick it by what you want from the ad. To talk to buyers or renters right away, use the <strong>Engagement</strong> objective with Messenger messages or [[post:whatsapp-reklami|click-to-WhatsApp ads]]. To collect details and call later, use the <strong>Leads</strong> objective with an instant form. Awareness works for introducing a new development, but don't expect it to bring enquiries on its own. We explain why the Boost button falls short in [[post:one-cikar|Boost post vs Ads Manager]].</p>
<table>
<thead><tr><th>Your goal</th><th>Objective</th><th>What to expect</th></tr></thead>
<tbody>
<tr><td>Talk right away</td><td>Engagement (messages)</td><td>Questions on WhatsApp/Messenger; needs fast replies</td></tr>
<tr><td>Collect buyer details</td><td>Leads (form)</td><td>Name, phone, budget and timing</td></tr>
<tr><td>Launch a development</td><td>Awareness or traffic</td><td>Reach and site visits; enquiries come later</td></tr>
</tbody>
</table>
<h2>How do you set up a real estate ad step by step?</h2>
<ol>
<li><strong>Advertise one listing or one project.</strong> A rental flat, a plot of land and a shop in the same ad speak to nobody.</li>
<li><strong>Choose the objective</strong> from the table above.</li>
<li><strong>Check the special ad category.</strong> If you target the US, Canada or Europe, tick “Housing” when you create the campaign.</li>
<li><strong>Keep the location tight.</strong> For a flat, the district it's in and nearby districts where buyers live are usually enough. For investment projects, add the cities your buyers actually live in.</li>
<li><strong>Use real photos and a short video.</strong> Rooms shot in daylight, a floor plan and the neighbourhood beat stock images.</li>
<li><strong>Put the price, size, room count and your license number in the copy.</strong> Hiding the price fills your inbox with “how much?” messages that never reply again.</li>
<li><strong>Keep the form short, with one qualifying question</strong> such as “When are you planning to move?” or “What's your budget range?”. The full form setup is in our [[post:form-reklami|Facebook lead ads guide]].</li>
<li><strong>Reply within the hour.</strong> Speed of follow-up matters as much as the ad itself.</li>
</ol>
<h2>How do you target buyers with Facebook ads for property?</h2>
<p>Facebook targeting for real estate starts with the property, not with interests. The person renting a flat and the person buying land as an investment live in different places and respond to different messages. This is how we plan audiences by property type:</p>
<table>
<thead><tr><th>Property</th><th>Location to target</th><th>Lead the ad with</th></tr></thead>
<tbody>
<tr><td>Rental flat</td><td>Its district plus areas within commuting distance</td><td>Rent, transport, move-in date</td></tr>
<tr><td>Home to live in</td><td>The same district and its neighbours</td><td>Price, room count, schools and transport</td></tr>
<tr><td>Land or investment project</td><td>The cities where buyers live, not where the land is</td><td>Price, zoning status, title details</td></tr>
<tr><td>Buyers abroad</td><td>Target country or city, in a separate ad set in their language</td><td>Price, buying process, languages you speak</td></tr>
</tbody>
</table>
<p>Once the location is right, don't stack age and interest filters on top of it: in a small area, every extra filter makes delivery harder. The price, photos and copy already sort serious buyers from browsers. If you advertise in the US, Canada or Europe, most of those filters aren't available anyway, as the next section on the Housing category explains.</p>
<h2>What should a real estate ad say? Copy examples</h2>
<p>Good property ad copy answers four questions in the first lines: where is it, how big is it, what does it cost and how do I see it? Fill the brackets with your listing's real details, and if you advertise property in Turkey, add the verified listing link described below:</p>
<ul>
<li><strong>For sale:</strong> “[Room count] flat for sale in [neighbourhood]. [Size], [floor], [one real standout feature]. Price: [amount]. Message us to book a viewing. [Agency name], license no. [number].”</li>
<li><strong>For rent:</strong> “[Room count] flat to rent near [station]. [Size], available from [date]. Rent: [amount] per month. Message us on WhatsApp to arrange a visit. License no. [number].”</li>
<li><strong>For sellers:</strong> “Thinking of selling your home in [area]? Let's talk through the local market and the sales process. [Agency name], license no. [number].”</li>
</ul>
<p>Skip claims you can't prove, such as “guaranteed return” or “best in the area”. Concrete details bring more serious enquiries and keep you clear of misleading-advertising rules.</p>
<h2>What is the Housing special ad category?</h2>
<p>Meta treats housing, employment and credit ads as special ad categories. According to Meta's developer documentation, the restrictions apply to housing advertisers based in the US or running ads targeted to the US, Canada or Europe; businesses outside those regions that don't target them can choose whether to apply the restrictions (<a href="https://developers.facebook.com/docs/marketing-api/audiences/special-ad-category" target="_blank" rel="noopener">Meta for Developers</a>). So a Turkish developer selling only to buyers in Turkey isn't required to, but one promoting an Antalya or Istanbul project to buyers in Germany or the Netherlands is.</p>
<p>When the category is on, the same documentation says:</p>
<ul>
<li>Age is generally fixed at 18–65+ and gender can't be targeted.</li>
<li>Location selections must include a minimum radius, and ZIP code targeting isn't available.</li>
<li>Detailed targeting options related to protected classes, and detailed targeting exclusions, aren't available.</li>
<li>Lookalike Audiences aren't available.</li>
</ul>
<p>For international buyers we therefore rely less on interest targeting and more on creative, language and message to attract the right people.</p>
<h2>What rules apply to property ads in Turkey?</h2>
<p>Under Turkey's real estate trade regulation, you can't operate as an agency without an authorization certificate. The Ministry of Trade states that all listings must show the certificate number and the trade name on it, that misleading information isn't allowed, and that businesses breaking these rules face administrative fines (<a href="https://ticaret.gov.tr/haberler/emlakcilik-faaliyetlerinde-yeni-duzen" target="_blank" rel="noopener">Turkish Ministry of Trade</a>). A social media ad is a listing too, so we recommend adding your certificate number to the copy or the image.</p>
<h3>Do Turkey's listing verification rules cover social media?</h3>
<p>Yes. Under the Electronic Listing Verification System (EİDS), listing portals haven't been able to publish property listings without authority verification since 1 January 2025 (<a href="https://ticaret.gov.tr/kurumsal-haberler/elektronik-ilan-dogrulama-sistemi-eids-yetki-dogrulama-uygulamasi-hayata-gecirildi" target="_blank" rel="noopener">Turkish Ministry of Trade</a>). In June 2026 the Ministry stated that the requirement also covers property listings on Instagram, Facebook and WhatsApp (<a href="https://ticaret.gov.tr/haberler/ticaret-bakanligi-sosyal-medyadaki-sahte-ilanlara-gecit-vermiyor-eids-kurallarina-aykiri-paylasimlara-karsi-yaptirimlar-kararlilikla-uygulaniyor" target="_blank" rel="noopener">Turkish Ministry of Trade</a>).</p>
<p>According to an October 2026 report, using photos, video and descriptions on social media requires the following (<a href="https://www.aa.com.tr/tr/ekonomi/sosyal-medyada-mevzuata-aykiri-tasinmaz-ve-tasit-ilani-veren-152-isletmeye-15-2-milyon-lira-ceza/4092385" target="_blank" rel="noopener">Anadolu Agency, in Turkish</a>):</p>
<ul>
<li>The post includes the link to the EİDS-verified listing.</li>
<li>The visuals and description belong to the property in that listing.</li>
<li>The listing price is shown.</li>
</ul>
<p>The same report says 152 businesses were fined a total of 15.2 million lira over non-compliant property and vehicle listings. We found no separate exemption for sponsored ads in these sources, so we recommend treating a Meta ad as a listing: add the verified listing link and the price to the copy. The rules changed during 2026, so confirm the current position with the provincial trade directorate before you publish.</p>
<h2>Why don't real estate ads bring messages?</h2>
<ul>
<li>The location is open to the whole city, so enquiries come from far away.</li>
<li>The campaign is optimized for views or engagement rather than messages or leads.</li>
<li>Price, size and location are missing from the ad.</li>
<li>Replies come hours later.</li>
</ul>
<p>If your ad gets impressions but nobody writes, work through [[post:mesaj-gelmiyor|why an ad gets impressions but no messages]]. If it isn't delivering at all, start with [[post:gosterilmiyor|why an active ad isn't delivering]].</p>
<h2>How should you set the budget?</h2>
<p>There's no single right budget in real estate; cost depends on the area, property type and competition. We start each listing with a focused audience and two or three creatives, then move budget to the ad that brings messages or leads after a few days. Spreading budget across many listings at once means none of them collects enough data. To work out the most you can pay per enquiry, use the method in [[post:reklam-butcesi|how much to spend on Meta ads]]. We use a similar local, radius-based setup in our [[post:guzellik|guide to beauty salon Facebook ads]].</p>
<h2>How can we help?</h2>
<p>If you'd like to plan campaigns for your agency or development together, see our [[services|Meta ads management for real estate]]. If you'd rather run the ads yourself, our [[training|live Meta ads training]] walks you through the setup on your own account with an instructor.</p>
""",
    "faq": [
      ("Are Facebook or Instagram ads better for real estate?", "Both run from one campaign in Meta Ads Manager. Leaving placements automatic and checking which platform brings messages and leads in the reports is better than picking one up front."),
      ("How do you target the right audience with Facebook ads for real estate?", "Start with location and property type: target the district and its neighbours for homes and rentals, and the cities where buyers live for land and investment projects. Keep other filters light and let the price, photos and copy qualify buyers. In the US, Canada and Europe, the Housing category limits age, gender, ZIP code and lookalike targeting."),
      ("Do real estate ads always need the Housing special ad category?", "Per Meta's documentation, it's required for housing ads targeting the US, Canada and Europe. Advertisers outside those regions that don't target them can choose whether to apply the restrictions."),
      ("Should a property ad show the agency license number in Turkey?", "Turkey's Ministry of Trade says all listings must show the authorization certificate number. We recommend treating social media ads as listings and adding the number to the copy or image."),
      ("Messages or lead forms for real estate ads?", "Messages suit fast conversations and answering questions on the spot; lead forms suit collecting buyer details to call later. One qualifying question in the form helps separate serious buyers."),
    ],
  },
},
{
  "key": "anaokulu-google",
  "date": "2026-11-29",
  "updated": "2026-12-17",
  "minutes": 8,
  "cat": ("Anaokulları", "Preschools"),
  "related": ["anaokulu-rehber", "anaokulu", "gosterilmiyor"],
  "tr": {
    "slug": "anaokulu-google-ads",
    "title": "Anaokulu için Google Ads: kurulum ve Meta'dan farkı",
    "desc": "Anaokulu için Google Ads nasıl kurulur? Okul çevresi konum ayarı, veli aramalarına göre anahtar kelime, negatif kelime, arama öğesi ve Meta reklamından farkı.",
    "answer": "Anaokulu veya kreş için Google Ads'te Arama kampanyası kurun, konumu okulunuzun çevresiyle ve orada bulunan kişilerle sınırlayın, “ilçe adı + anaokulu” gibi veli aramalarını ifade veya tam eşlemeyle hedefleyin ve “iş ilanı”, “öğretmen maaşı” gibi alakasız aramaları negatif kelime olarak ekleyin. Google, okul arayan veliyi yakalar; Meta ise henüz aramaya başlamamış veliye okulunuzu tanıtır, bu yüzden iki kanal birbirinin yerine değil, tamamlayıcısı olarak çalışır.",
    "body": """
<p>Anaokulu reklamı denince çoğu okul önce İnstagram'ı düşünür. Oysa kayıt döneminde velilerin önemli bir kısmı Google'a “yakınımdaki anaokulu” ya da “Kadıköy anaokulu” yazarak başlar. Meta tarafındaki kurulumu [[post:anaokulu-rehber|anaokulu reklamı nasıl yapılır rehberimizde]] adım adım anlattık; bu yazıda aynı okul için Google Ads tarafını nasıl kurduğumuzu ve iki kanalın nasıl birlikte çalıştığını anlatıyoruz.</p>
<h2>Anaokulu için Google Ads mı, Meta reklamı mı?</h2>
<p>İki kanal farklı anlarda veliye ulaşır. Google Arama reklamları, sizin seçtiğiniz anahtar kelimelerle eşleşen bir arama yapıldığında gösterilir (<a href="https://support.google.com/google-ads/answer/7478529?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Yani veli zaten okul arıyordur. Meta reklamları ise veli henüz arama yapmadan, akışında gezinirken karşısına çıkar.</p>
<table>
<thead><tr><th></th><th>Google Arama reklamı</th><th>Meta reklamı</th></tr></thead>
<tbody>
<tr><td>Veli hangi aşamada?</td><td>Okul arıyor</td><td>Henüz aramıyor olabilir</td></tr>
<tr><td>Hedefleme neye dayanır?</td><td>Aranan kelime ve konum</td><td>Konum, yaş ve kitle</td></tr>
<tr><td>Veli ne yapar?</td><td>Arar, siteye girer, yol tarifi alır</td><td>Mesaj atar veya form doldurur</td></tr>
<tr><td>Güçlü olduğu alan</td><td>Hazır talebi yakalamak</td><td>Okulu tanıtmak ve talep oluşturmak</td></tr>
</tbody>
</table>
<p>Bütçeniz sınırlıysa ve bölgenizde okul araması yapılıyorsa Google Arama reklamı hızlı bir başlangıç olabilir. Bölgede arama azsa ya da okulunuz yeniyse önce Meta ile tanınırlık oluşturmak daha mantıklıdır.</p>
<h2>Anaokulu ve kreş için Google Ads adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Ölçeceğiniz sonucu belirleyin.</strong> Telefon araması, form gönderimi ya da WhatsApp tıklaması: hangisini kayıt sürecinin başlangıcı sayıyorsanız onu dönüşüm olarak tanımlayın. Google Ads, reklam tıklamasından sonra gerçekleşen bu işlemleri dönüşüm takibiyle ölçer (<a href="https://support.google.com/google-ads/answer/1722022?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>).</li>
<li><strong>Arama kampanyası açın.</strong> Yerel bir okul için başlangıçta en kontrollü yapı, yalnızca Google Arama ağında gösterilen bir kampanyadır.</li>
<li><strong>Konumu okulun çevresiyle sınırlayın.</strong> İlçe seçebilir ya da okulunuzun adresi çevresinde bir yarıçap belirleyebilirsiniz (<a href="https://support.google.com/google-ads/answer/1722043?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Gelişmiş konum seçeneklerinde hedef bölgede bulunan ya da düzenli olarak orada bulunan kişileri seçmek, bölgeyle yalnızca ilgilenen uzak kullanıcılara gösterimi azaltır (<a href="https://support.google.com/google-ads/answer/1722038?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>).</li>
<li><strong>Veli aramalarına göre anahtar kelime seçin.</strong> Okul türü ve bölgeyi birleştiren kelimelerle başlayın; ifade ve tam eşleme, reklamın hangi aramalarda çıkacağını daha sıkı kontrol etmenizi sağlar.</li>
<li><strong>Negatif kelimeleri baştan ekleyin.</strong> Negatif anahtar kelimeler, reklamınızın alakasız aramalarda gösterilmesini engeller (<a href="https://support.google.com/google-ads/answer/2453972?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>).</li>
<li><strong>Arama ve konum öğelerini ekleyin.</strong> Arama öğesi reklamda telefon numaranızı gösterir ve velinin tek dokunuşla aramasını sağlar (<a href="https://support.google.com/google-ads/answer/2453991?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Konum öğesi ise Google İşletme Profilinizdeki adresi reklama ekler (<a href="https://support.google.com/google-ads/answer/2404182?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>).</li>
<li><strong>Reklamı doğru sayfaya bağlayın.</strong> Veli tıkladığında yaş grupları, okul saatleri, adres ve iletişim bilgisinin tek ekranda göründüğü bir sayfaya gelmeli.</li>
</ol>
<h2>Hangi anahtar kelimelerle başlamalısınız?</h2>
<p>Velinin aradığı şey genellikle üç parçadan oluşur: okul türü, bölge ve bir özellik. Başlangıç listesi için şu grupları kullanıyoruz:</p>
<ul>
<li><strong>Okul türü + bölge:</strong> “Kadıköy anaokulu”, “Ataşehir kreş”, “Moda anaokulu”.</li>
<li><strong>Yakınlık aramaları:</strong> “yakınımdaki anaokulu”, “yakın kreş”.</li>
<li><strong>Özellik aramaları:</strong> “İngilizce anaokulu”, “Montessori anaokulu”, “tam gün kreş”; yalnızca okulunuzda gerçekten varsa.</li>
<li><strong>Okulunuzun adı:</strong> Meta reklamınızı gören veli sonra adınızı aratabilir; kendi adınızla küçük bir marka grubu açmak bu aramaları kaçırmamanızı sağlar.</li>
</ul>
<p>Negatif listeye ise “iş ilanı”, “öğretmen alımı”, “maaş”, “staj”, “boyama sayfası”, “etkinlik örnekleri” ve hizmet vermediğiniz ilçe adlarını ekleyin. Arama terimleri raporunu ilk haftalarda sık kontrol edip listeyi büyütün.</p>
<h2>Google Ads'te velileri doğrudan hedefleyebilir misiniz?</h2>
<p>Arama kampanyasında hayır. Google Ads'te “ebeveynlik durumu” adında bir demografi ayarı var, ancak Google bu ayarı Arama kampanyaları için sunmuyor; Görüntülü Reklam Ağı ve Video gibi kampanya türlerinde kullanılabiliyor (<a href="https://support.google.com/google-ads/answer/2580282?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Seçenekler de “ebeveyn”, “ebeveyn değil” ve “bilinmiyor” ile sınırlı (<a href="https://support.google.com/google-ads/answer/2580383?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>); yani bu ayar tek başına okul öncesi çağda çocuğu olan veliyi ayırmaz.</p>
<p>Arama tarafında veliyi ayıran şey yazdığı kelimedir: “Ataşehir kreş” arayan kişi büyük olasılıkla okul arayan bir velidir. Bu yüzden önce kelime listesini ve konumu doğru kurmanızı, ebeveynlik ayarını ise ileride tanıtım amaçlı bir video ya da görüntülü reklam kampanyası açarsanız denemenizi öneririz.</p>
<h2>Anaokulu arama reklamında ne yazmalı? Örnek metinler</h2>
<p>Duyarlı arama ağı reklamına en az 3, en fazla 15 başlık ve en az 2, en fazla 4 açıklama girersiniz; başlıklar 30, açıklamalar 90 karakterle sınırlıdır (<a href="https://support.google.com/google-ads/answer/7684791?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Google bu parçaları farklı birleşimlerle gösterdiği için her başlık tek başına anlamlı olmalı. Aşağıdaki örnekleri kendi okulunuzun bilgileriyle değiştirin:</p>
<table>
<thead><tr><th>Velinin araması</th><th>Örnek başlık</th><th>Örnek açıklama</th></tr></thead>
<tbody>
<tr><td>Okul türü + bölge</td><td>Kadıköy'de Anaokulu</td><td>3-6 yaş grupları, bahçeli bina. Okulu gezmek için bugün bizi arayın.</td></tr>
<tr><td>Çalışan veli</td><td>Tam Gün Kreş, Ataşehir</td><td>Çalışan velilere uygun saatler. Yaş gruplarını ve ders saatlerini inceleyin.</td></tr>
<tr><td>Özellik araması</td><td>İngilizce Anaokulu</td><td>Günlük programımızı görün, öğretmenlerimizle tanışmak için randevu alın.</td></tr>
<tr><td>Kayıt dönemi</td><td>Anaokulu Kayıtları Başladı</td><td>Okul ziyareti için size uygun günü seçin, sorularınızı yüz yüze cevaplayalım.</td></tr>
</tbody>
</table>
<p>Metinde yalnızca okulunuzda gerçekten olan özellikleri yazın. Millî Eğitim Bakanlığı'na bağlı özel bir kurumsanız okul adına da dikkat edin: yönetmeliğe göre kurumlar reklam ve ilanlarında yalnızca kurum açma izni ile ruhsatta yer alan adı veya kısaltmasını kullanabilir (<a href="https://www.aile.gov.tr/eyhgm/mevzuat/ulusal-mevzuat/yonetmelikler/milli-egitim-bakanligi-ozel-ogretim-kurumlari-yonetmeligi/" target="_blank" rel="noopener">Özel Öğretim Kurumları Yönetmeliği, madde 7</a>).</p>
<h2>Kreş ve anaokulunu aynı kampanyada mı toplamalısınız?</h2>
<p>İki yaş grubuna da hizmet veriyorsanız tek kampanya yeterli, ama reklam gruplarını ayırın. “Kreş” arayan veli çoğunlukla daha küçük bir çocuk için tam gün bakım saatlerini, “anaokulu” arayan veli ise eğitim programını merak eder. Her grubun kendi kelimeleri, kendi başlıkları ve mümkünse kendi sayfası olsun. Yalnızca bir yaş grubuna hizmet veriyorsanız diğer kelimeyi hemen negatife eklemeyin; bazı veliler iki kelimeyi birbirinin yerine kullanır. Önce arama terimleri raporuna bakın.</p>
<h2>Google Ads bütçesini nasıl belirlemelisiniz?</h2>
<p>Tek bir doğru rakam yok; maliyet bölgenize, rekabete ve seçtiğiniz kelimelere göre değişir. Bizim yaklaşımımız, kampanyayı birkaç güçlü kelime grubuyla dar başlatmak, dönüşümleri iki üç hafta izlemek ve bütçeyi yalnızca arama ya da form getiren kelimelere kaydırmaktır. Bütçeyi çok sayıda kelimeye yaymak, her kelimenin yeterli veri toplamasını geciktirir. Meta tarafı için aynı hesabı [[post:reklam-butcesi|Meta reklam bütçesi hesaplama rehberimizde]] örnekle yaptık. Kayıt dönemi dışında bütçeyi düşürüp marka ve yakınlık aramalarını açık tutmak da, okul arayan veliyi yıl boyunca kaçırmamanızı sağlar.</p>
<h2>Google ve Meta reklamları birlikte nasıl çalışır?</h2>
<p>Kayıt döneminden önce Meta reklamlarıyla okulunuzu çevredeki velilere tanıtırsınız; gerçek sınıf görselleri ve öğretmen tanıtımları burada güven oluşturur. Kayıt dönemi yaklaştıkça okul araması yapan veliyi Google'da karşılarsınız. Meta tarafında hangi kurallara dikkat ettiğimizi [[post:anaokulu|anaokulu reklamlarında doğru veliye ulaşmanın 4 kuralı]] yazımızda özetledik. İki kanalda da aynı adresi, aynı yaş gruplarını ve aynı ziyaret davetini kullanmak veliye tutarlı bir mesaj verir.</p>
<h2>Sık yapılan hatalar nelerdir?</h2>
<ul>
<li>Konumu tüm şehre açık bırakmak ve uzak ilçelerden tıklama almak.</li>
<li>Geniş eşlemeyle başlayıp negatif kelime eklememek.</li>
<li>Dönüşüm takibi kurmadan kampanyayı tıklama sayısıyla değerlendirmek.</li>
<li>Reklamı, kayıt bilgisi olmayan genel bir ana sayfaya bağlamak.</li>
<li>Arama öğesindeki telefona okul saatlerinde kimsenin bakmaması; reklam saatlerini telefonun açık olduğu saatlerle uyumlu tutun.</li>
</ul>
<h2>Bu kurulumda nasıl destek alabilirsiniz?</h2>
<p>Biz Meta reklamlarına odaklanan bir ajansız; anaokullarıyla çalışırken Google tarafının da yukarıdaki temel kurallarla kurulduğundan emin olmak istiyoruz. Meta tarafını birlikte planlamak için [[services|anaokulları için Meta reklam yönetimi]] hizmetimize bakabilirsiniz. Meta reklamlarını kendi hesabınızda öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] kurulumu eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Anaokulu için Google Ads mı daha iyi, Meta reklamı mı?", "Biri diğerinden her zaman daha iyi değildir. Google Arama reklamı okul arayan veliyi yakalar, Meta reklamı ise henüz aramaya başlamamış veliye okulunuzu tanıtır. Bölgenizde okul araması varsa Google, okulunuz yeniyse ya da arama azsa Meta daha iyi bir başlangıç olabilir."),
      ("Anaokulu Google reklamında konum nasıl ayarlanır?", "Kampanya ayarlarında ilçe seçebilir ya da okulunuzun adresi çevresinde bir yarıçap belirleyebilirsiniz. Gelişmiş konum seçeneklerinde hedef bölgede bulunan kişileri seçmek, uzak kullanıcılara gösterimi azaltır."),
      ("Anaokulu için hangi anahtar kelimeler kullanılmalı?", "Okul türünü ve bölgeyi birleştiren aramalarla başlayın: “ilçe adı + anaokulu”, “yakınımdaki kreş” gibi. Okulunuzda gerçekten olan özellikleri ve okulunuzun adını da ekleyin."),
      ("Google Ads'te negatif anahtar kelime neden önemli?", "Negatif kelimeler reklamınızın “öğretmen iş ilanı” ya da “boyama sayfası” gibi alakasız aramalarda gösterilmesini engeller; böylece bütçe yalnızca okul arayan velilere harcanır."),
      ("Google Ads'te veliler hedeflenebilir mi?", "Arama kampanyalarında ebeveynlik durumu ayarı yoktur; veliye, yazdığı aramayla ulaşırsınız. Bu ayar Görüntülü Reklam Ağı ve Video gibi kampanya türlerinde kullanılabilir ve çocuğun yaşını tek başına ayırmaz."),
    ],
  },
  "en": {
    "slug": "google-ads-for-preschools",
    "title": "Google Ads for preschools and childcare centers: setup and Meta comparison",
    "desc": "How to set up Google Ads for preschools and childcare centers: location targeting around your school, parent search keywords, negative keywords, call assets and when Meta ads fit.",
    "answer": "To run Google Ads for a preschool, daycare or childcare center, set up a Search campaign, limit the location to the area around your school and to people who are actually there, target parent searches like “preschool near me” or “[neighborhood] preschool” with phrase or exact match, and add negative keywords such as “teacher jobs”. Google catches parents who are already searching; Meta ads introduce your school to parents who haven't started yet, so the two work best together.",
    "body": """
<p>When preschools think about advertising, they usually think about Instagram first. But during enrollment season many parents start on Google with a search like “preschool near me”. We covered the Meta side step by step in [[post:anaokulu-rehber|our guide to advertising a preschool to parents]]; this post shows how we set up Google Ads for the same school and how the two channels work together.</p>
<h2>Google Ads or Meta ads for a preschool?</h2>
<p>The two channels reach parents at different moments. Google Search ads show when someone searches for terms that match the keywords you choose (<a href="https://support.google.com/google-ads/answer/7478529?hl=en" target="_blank" rel="noopener">Google Ads Help</a>), so the parent is already looking for a school. Meta ads appear while parents scroll their feed, often before they've searched at all.</p>
<table>
<thead><tr><th></th><th>Google Search ads</th><th>Meta ads</th></tr></thead>
<tbody>
<tr><td>Where is the parent?</td><td>Searching for a school</td><td>May not be searching yet</td></tr>
<tr><td>Targeting is based on</td><td>Search terms and location</td><td>Location, age and audience</td></tr>
<tr><td>What the parent does</td><td>Calls, visits the site, gets directions</td><td>Sends a message or fills in a form</td></tr>
<tr><td>Best at</td><td>Capturing existing demand</td><td>Introducing the school and creating demand</td></tr>
</tbody>
</table>
<p>If your budget is tight and parents in your area search for schools, Google Search can be a quick start. If search volume is low or your school is new, building awareness with Meta first usually makes more sense.</p>
<h2>How do you set up Google Ads for preschools and childcare centers?</h2>
<ol>
<li><strong>Decide what you'll measure.</strong> A phone call, a form submission or a WhatsApp click: whichever counts as the start of enrollment, set it up as a conversion. Google Ads measures these actions after an ad click with conversion tracking (<a href="https://support.google.com/google-ads/answer/1722022?hl=en" target="_blank" rel="noopener">Google Ads Help</a>).</li>
<li><strong>Create a Search campaign.</strong> For a local school, a campaign that runs only on Google Search is the most controllable place to start.</li>
<li><strong>Limit the location to your area.</strong> Pick your district or set a radius around the school's address (<a href="https://support.google.com/google-ads/answer/1722043?hl=en" target="_blank" rel="noopener">Google Ads Help</a>). In the advanced location options, targeting people who are in or regularly in your area cuts impressions to distant users who are only interested in it (<a href="https://support.google.com/google-ads/answer/1722038?hl=en" target="_blank" rel="noopener">Google Ads Help</a>).</li>
<li><strong>Choose keywords from parent searches.</strong> Start with terms that combine school type and area; phrase and exact match give you tighter control over which searches trigger your ad.</li>
<li><strong>Add negative keywords from day one.</strong> Negative keywords stop your ad from showing on irrelevant searches (<a href="https://support.google.com/google-ads/answer/2453972?hl=en" target="_blank" rel="noopener">Google Ads Help</a>).</li>
<li><strong>Add call and location assets.</strong> A call asset shows your phone number so parents can call in one tap (<a href="https://support.google.com/google-ads/answer/2453991?hl=en" target="_blank" rel="noopener">Google Ads Help</a>), and a location asset adds the address from your Google Business Profile (<a href="https://support.google.com/google-ads/answer/2404182?hl=en" target="_blank" rel="noopener">Google Ads Help</a>).</li>
<li><strong>Send the click to the right page.</strong> Parents should land on a page that shows age groups, hours, address and contact details on one screen.</li>
</ol>
<h2>Which keywords should a preschool start with?</h2>
<p>A parent's search usually has three parts: school type, area and a feature. Our starting list uses these groups:</p>
<ul>
<li><strong>School type + area:</strong> “Brooklyn preschool”, “daycare in Park Slope”.</li>
<li><strong>Near-me searches:</strong> “preschool near me”, “daycare near me”.</li>
<li><strong>Feature searches:</strong> “Montessori preschool”, “bilingual preschool”, “full-day daycare”, only if your school really offers them.</li>
<li><strong>Your school's name:</strong> parents who see your Meta ad may search for you later; a small brand ad group makes sure you don't miss them.</li>
</ul>
<p>For negatives, start with “jobs”, “teacher salary”, “hiring”, “internship”, “coloring pages”, “activity ideas” and the names of areas you don't serve. Check the search terms report often in the first weeks and keep extending the list.</p>
<h2>Can you target parents directly on Google Ads?</h2>
<p>Not in Search campaigns. Google Ads has a “parental status” demographic setting, but Google doesn't offer it for Search; it's available in other campaign types such as Display and Video (<a href="https://support.google.com/google-ads/answer/2580282?hl=en" target="_blank" rel="noopener">Google Ads Help</a>). The options are also broad: parent, not a parent, or unknown (<a href="https://support.google.com/sa360/answer/12025344?hl=en" target="_blank" rel="noopener">Search Ads 360 Help</a>). The setting alone won't single out parents of preschool-age children.</p>
<p>On Search, the query does the targeting for you. Someone typing “daycare near me” is very likely a parent looking for a place. Get the keyword list and location right first, and try parental status later if you run a Display or Video campaign for awareness.</p>
<h2>What should preschool and daycare Google ads say? Examples</h2>
<p>A responsive search ad takes 3 to 15 headlines of up to 30 characters and 2 to 4 descriptions of up to 90 characters (<a href="https://support.google.com/google-ads/answer/7684791?hl=en" target="_blank" rel="noopener">Google Ads Help</a>). Google mixes and matches them, so each headline has to make sense on its own. Swap in your own school's details:</p>
<table>
<thead><tr><th>What the parent searches</th><th>Example headline</th><th>Example description</th></tr></thead>
<tbody>
<tr><td>School type + area</td><td>Preschool in Park Slope</td><td>Ages 3 to 5, small classes and a garden. Call today to book a school tour.</td></tr>
<tr><td>Working parent</td><td>Full-Day Daycare Near You</td><td>Hours that fit a working day. See our age groups, schedule and location.</td></tr>
<tr><td>Feature search</td><td>Bilingual Preschool Program</td><td>See what a typical day looks like and book a time to meet our teachers.</td></tr>
<tr><td>Enrollment season</td><td>Preschool Enrollment Is Open</td><td>Pick a day to visit, see the classrooms and get your questions answered.</td></tr>
</tbody>
</table>
<p>Only advertise features your school really has. If parents arrive expecting a garden or full-day care and don't find it, you've paid for a click and lost their trust.</p>
<h2>Are Google Ads for childcare centers and daycares set up differently?</h2>
<p>The steps are the same, but the ad groups shouldn't be. A parent searching “daycare” or “childcare center” often needs care for a younger child and checks hours first, while a parent searching “preschool” looks at the program. If you offer both, keep one campaign and split them:</p>
<ul>
<li><strong>Childcare and daycare group:</strong> “daycare near me”, “childcare center in [neighborhood]”, “infant daycare”. Lead with hours, ages and location.</li>
<li><strong>Preschool group:</strong> “preschool near me”, “pre-K in [neighborhood]”. Lead with the program, teachers and school visits.</li>
</ul>
<p>If your center is in the United States, also check Local Services Ads, a separate Google ad format. Google's US screening page lists both child care and preschool among its business categories and sets license requirements for them (<a href="https://support.google.com/localservices/answer/12174778?co=GENIE.CountryCode%3DUS&amp;hl=en" target="_blank" rel="noopener">Local Services Help</a>). Confirm availability for your area before you plan a budget around it.</p>
<h2>How much should a preschool spend on Google Ads?</h2>
<p>There's no single right number; costs depend on your area, competition and keywords. Our approach is to start narrow with a few strong keyword groups, watch conversions for two or three weeks, and move budget only to the keywords that bring calls or forms. Spreading a small budget across many keywords delays the data each one needs. For the Meta side, our guide to [[post:reklam-butcesi|how much to spend on Meta ads]] works through the same calculation. Outside enrollment season, lowering the budget but keeping brand and near-me searches running means you still catch parents who search year-round.</p>
<h2>How do Google and Meta ads work together?</h2>
<p>Before enrollment season, Meta ads introduce your school to nearby parents; real classroom photos and teacher introductions build trust there. As enrollment approaches, Google catches the parents who search. We summarized the rules we follow on the Meta side in [[post:anaokulu|4 rules for reaching the right parents with preschool ads]]. Using the same address, age groups and visit invitation on both channels gives parents one consistent message.</p>
<h2>What are the most common mistakes?</h2>
<ul>
<li>Leaving the location open to the whole city and paying for clicks from far away.</li>
<li>Starting with broad match and no negative keywords.</li>
<li>Judging the campaign by clicks without conversion tracking.</li>
<li>Sending the ad to a generic homepage with no enrollment details.</li>
<li>Showing a call asset when nobody answers the phone; keep ad hours in line with the hours someone can pick up.</li>
</ul>
<h2>How can you get help with this setup?</h2>
<p>We're an agency focused on Meta ads; when we work with preschools, we also make sure the Google side follows the basics above. To plan the Meta side together, see our [[services|Meta ads management for preschools]]. If you'd rather learn Meta ads on your own account, our [[training|live Meta ads training]] walks you through the setup with an instructor.</p>
""",
    "faq": [
      ("Are Google Ads or Meta ads better for a preschool?", "Neither is always better. Google Search ads catch parents already searching for a school, while Meta ads introduce your school to parents who haven't started searching. If parents in your area search for schools, Google is a good start; if your school is new or searches are rare, start with Meta."),
      ("How do I set location targeting for preschool Google Ads?", "In campaign settings, pick your district or set a radius around your school's address. In the advanced location options, targeting people who are in or regularly in your area reduces impressions to distant users."),
      ("Which keywords should a preschool use in Google Ads?", "Start with searches that combine school type and area, such as “preschool near me” or “[neighborhood] daycare”, then add features your school really offers and your school's name."),
      ("Why do negative keywords matter for preschool ads?", "Negative keywords stop your ad from showing on irrelevant searches like “teacher jobs” or “coloring pages”, so your budget goes to parents looking for a school."),
      ("Do Google Ads work for daycares and childcare centers too?", "Yes, the setup is the same as for a preschool. Put daycare and childcare searches in their own ad group, lead with hours, ages and location, and keep preschool searches in a separate group that talks about the program."),
    ],
  },
},
{
  "key": "gosterilmiyor",
  "date": "2026-11-28",
  "updated": "2026-12-29",
  "minutes": 8,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["mesaj-gelmiyor", "reddedildi", "one-cikar"],
  "tr": {
    "slug": "reklam-aktif-ama-gosterilmiyor",
    "title": "Reklamınız aktif ama gösterilmiyor mu? 7 sebep ve çözüm",
    "desc": "Reklamınız aktif ama gösterilmiyor mu? Teslim edilmiyor, Hazırlanıyor ve İncelemede ne demek; ödeme, bütçe, kitle, teklif ve takvim için 7 adımlı kontrol.",
    "answer": "Reklam Yöneticisi'nde reklamınız aktif görünüyor ama gösterim almıyorsa önce Teslimat sütununa bakın: reklam incelemede, reddedilmiş ya da kısıtlanmış olabilir. Sorun yoksa sırasıyla ödeme yöntemini, bütçenin yeterliliğini, kitlenin çok dar olup olmadığını, teklif sınırını ve kampanya, reklam seti, reklam düzeylerinin takvimini kontrol edin.",
    "body": """
<p>“Reklamı açtım, durumu aktif yazıyor ama bir gündür tek gösterim yok.” Bu mesajı haftada birkaç kez alıyoruz. Gösterim alıp mesaj getirmeyen reklam ayrı bir sorundur; onu [[post:mesaj-gelmiyor|reklam gösterim alıyor ama mesaj gelmiyorsa bakılacak 5 sebep]] yazımızda anlattık. Bu yazı bir adım öncesiyle, yani reklamın hiç ya da neredeyse hiç gösterilmemesiyle ilgili.</p>
<h2>Reklamın gerçekten yayında olup olmadığını nasıl anlarsınız?</h2>
<p>Reklam Yöneticisi'nde kampanya, reklam seti ve reklam ayrı ayrı açılıp kapatılabilir. Bir reklamın yayına girmesi için üç düzeyin de açık olması gerekir. Ardından her düzeyde <strong>Teslimat</strong> sütununa bakın: “İncelemede”, “Reddedildi”, “Öğrenme sınırlı” ya da “Bütçe çok düşük” gibi ifadeler sorunun nerede olduğunu çoğu zaman doğrudan söyler. Meta, yavaşlayan ya da duran kampanyalar için ayrı bir sorun giderme rehberi yayımlıyor (<a href="https://www.facebook.com/business/help/388669258876309" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</p>
<h2>Teslimat durumları ne anlama gelir?</h2>
<p>Bir şeyi değiştirmeden önce Teslimat sütununda tam olarak ne yazdığını okuyun. Her durum farklı bir çözüme işaret eder:</p>
<table>
<thead><tr><th>Durum</th><th>Anlamı</th><th>Ne yapmalı?</th></tr></thead>
<tbody>
<tr><td>Aktif</td><td>Reklam onaylı ve açık</td><td>Gösterim yoksa aşağıdaki 7 sebebe bakın</td></tr>
<tr><td>İncelemede</td><td>Meta reklamı politikalara göre kontrol ediyor</td><td>Bekleyin, reklamı düzenlemeyin</td></tr>
<tr><td>Hazırlanıyor (Preparing)</td><td>İnceleme geçti, sistem reklamı uygun teklif ve kitleyle eşleştiriyor</td><td>Yayının ilk saatlerinde normaldir; uzun sürerse bütçe, kitle ve teklif sınırına bakın</td></tr>
<tr><td>Planlandı</td><td>Reklam onaylı ama başlangıç tarihi ileride</td><td>Tarihleri kontrol edin</td></tr>
<tr><td>İşleniyor</td><td>Meta yaptığınız değişikliği uyguluyor</td><td>Birkaç dakika ile birkaç saat bekleyin</td></tr>
<tr><td>Teslim edilmiyor (Not delivering)</td><td>Bir şey reklamın gösterilmesini engelliyor</td><td>Durumun üzerine gelip gerekçeyi okuyun</td></tr>
<tr><td>Reddedildi</td><td>Reklam, reklam standartlarına uymuyor</td><td>Gerekçeyi düzeltin ya da inceleme isteyin</td></tr>
<tr><td>Öğrenme sınırlı</td><td>Reklam yayında ama yeterli sonuç yok</td><td>Setleri birleştirin, kitleyi genişletin</td></tr>
</tbody>
</table>
<p>Durum açıklamalarını Meta'nın yardım içeriklerini aktaran <a href="https://bir.ch/blog/meta-ad-status" target="_blank" rel="noopener">Birch</a> rehberinden ve “Hazırlanıyor” için <a href="https://www.jonloomer.com/qvt/what-the-preparing-status-means/" target="_blank" rel="noopener">Jon Loomer</a> yazısından derledik. Meta İşletme Yardım Merkezi'nin tanımına göre “Hazırlanıyor” durumundaki bir reklam incelemeyi geçmiştir ve teslimat sistemi onu doğru teklif ve kitleyle eşleştirmektedir; reklam ilk gösterimini aldığında öğrenme aşamasına girer ya da aktif olur (<a href="https://www.jonloomer.com/qvt/what-the-preparing-status-means/" target="_blank" rel="noopener">Jon Loomer</a>). Bu durumun ne kadar süreceğine dair Meta'nın verdiği sabit bir süre yok; bazı reklamverenlerin birkaç saat bu durumda kaldığı belirtiliyor.</p>
<h3>“Teslim edilmiyor” yazıyor ama altında aktif reklam seti yoksa?</h3>
<p>Kampanya düzeyinde “Teslim edilmiyor” görüyor ve gerekçe olarak aktif reklam seti ya da reklam olmadığını okuyorsanız sorun kampanyada değil, altındaki düzeylerdedir: reklam setleri ya da reklamlar kapalı, silinmiş, reddedilmiş, incelemede ya da bitiş tarihi geçmiş olabilir. Kampanyayı açıp kapatmak yerine reklam seti ve reklam sekmelerine geçip her birinin durumunu tek tek kontrol edin.</p>
<h2>Reklam neden gösterilmiyor? En sık 7 sebep</h2>
<table>
<thead><tr><th>Sebep</th><th>Nerede görürsünüz?</th><th>Ne yapmalı?</th></tr></thead>
<tbody>
<tr><td>1. Reklam incelemede</td><td>Teslimat: İncelemede</td><td>Bekleyin, bu sırada reklamı düzenlemeyin</td></tr>
<tr><td>2. Reklam reddedildi veya kısıtlandı</td><td>Teslimat: Reddedildi, Hesap Kalitesi</td><td>Politika gerekçesini okuyun, düzeltin ya da inceleme isteyin</td></tr>
<tr><td>3. Ödeme sorunu</td><td>Faturalandırma ve ödemeler</td><td>Kartı veya ödenmemiş bakiyeyi kontrol edin</td></tr>
<tr><td>4. Bütçe çok düşük</td><td>Teslimat uyarısı</td><td>Bütçeyi artırın ya da reklam setlerini birleştirin</td></tr>
<tr><td>5. Kitle çok dar</td><td>Kitle tanımı göstergesi</td><td>Lokasyonu ve hariç tutmaları gözden geçirin</td></tr>
<tr><td>6. Teklif sınırı çok düşük</td><td>Reklam seti teklif stratejisi</td><td>Sınırı yükseltin ya da en düşük maliyete dönün</td></tr>
<tr><td>7. Takvim veya kapalı düzey</td><td>Başlangıç ve bitiş tarihleri</td><td>Tarihleri ve üç düzeyin açık olduğunu kontrol edin</td></tr>
</tbody>
</table>
<h3>1. Reklam hâlâ incelemede</h3>
<p>Her reklam yayına girmeden önce Meta'nın reklam standartlarına göre incelenir; bu süreçte durum “İncelemede” görünür (<a href="https://www.facebook.com/business/help/204798856225114" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). İnceleme süresi değişebilir. Beklerken görsel, metin ya da hedef değiştirmek reklamı yeniden incelemeye gönderebileceği için acele düzenlemeden kaçının.</p>
<h3>2. Reklam reddedildi ya da hesap kısıtlandı</h3>
<p>Reklam <a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Reklam Standartları</a>'na uymuyorsa reddedilir ve hiç gösterilmez. Ret gerekçesi reklamın yanında ve Hesap Kalitesi ekranında yazar. En sık ret sebeplerini ve düzeltme adımlarını [[post:reddedildi|Meta reklamı reddedildiğinde ne yapmalı]] yazımızda topladık. Kısıtlama tek reklamda değil hesabın kendisindeyse [[post:hesap-kisitlandi|Meta reklam hesabı kısıtlandı rehberimize]] bakın. Gerekçe hatalıysa yeniden inceleme isteyebilirsiniz; Meta politika uygulamalarını ve itiraz yollarını ayrıca açıklıyor (<a href="https://www.facebook.com/business/help/505720160452817" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</p>
<h3>3. Ödeme yönteminde sorun var</h3>
<p>Kart reddedildiyse ya da hesapta ödenmemiş bakiye varsa reklamlar durur. Faturalandırma ekranında uyarı olup olmadığına bakın; kartın internet alışverişine ve yurt dışı işlemlere açık olduğunu bankanızla teyit edin.</p>
<h3>4. Bütçe, hedeflenen sonuç için çok düşük</h3>
<p>Meta, bütçe seçtiğiniz optimizasyon hedefi için yetersiz kaldığında “Bütçe çok düşük” uyarısı gösterir (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Küçük bir bütçeyi birçok reklam setine bölmek bu sorunu büyütür; önce setleri birleştirmeyi deneyin. Bütçeyi baştan doğru belirlemek için [[post:reklam-butcesi|Meta reklam bütçesi ne kadar olmalı]] rehberimize bakabilirsiniz.</p>
<h3>5. Kitle gereğinden dar</h3>
<p>Çok küçük bir lokasyon, üst üste eklenmiş ilgi alanları ve geniş hariç tutma listeleri birleşince gösterilecek kimse kalmayabilir. Meta, düşük teslimat yaşayan kampanyalar için kitleyi genişletmeyi öneriyor (<a href="https://www.facebook.com/business/help/1726703664294651" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Yerel işletmelerde dengeyi nasıl kurduğumuzu [[post:anaokulu-rehber|anaokulu reklamı nasıl yapılır rehberimizde]] okul çevresi örneğiyle anlattık.</p>
<h3>6. Teklif sınırı ya da maliyet hedefi çok düşük</h3>
<p>Teklif sınırı kullanıyorsanız ve sınır, açık artırmada kazanmak için gereken seviyenin altındaysa reklam gösterilmeyebilir. Meta teklif sınırı için en iyi uygulamaları ayrıca paylaşıyor (<a href="https://www.facebook.com/business/help/586282251886816" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Emin değilseniz önce en düşük maliyet stratejisiyle başlayın.</p>
<h3>7. Takvim ya da kapalı bir düzey</h3>
<p>Başlangıç tarihi ileri bir güne ayarlanmış, bitiş tarihi geçmiş ya da reklam takvimi yalnızca belirli saatlere sınırlanmış olabilir. Kampanya açık ama reklam seti kapalıysa da reklam yayına girmez.</p>
<h2>Adım adım kontrol listesi</h2>
<ol>
<li>Kampanya, reklam seti ve reklamın üçünün de açık olduğunu doğrulayın.</li>
<li>Her düzeyde Teslimat sütununu okuyun; uyarının üzerine gelip açıklamasına bakın.</li>
<li>Hesap Kalitesi ekranında ret veya kısıtlama olup olmadığını kontrol edin.</li>
<li>Faturalandırma ekranında ödeme uyarısı olup olmadığına bakın.</li>
<li>Bütçeyi ve reklam seti sayısını gözden geçirin.</li>
<li>Kitle tanımını, lokasyon yarıçapını ve hariç tutmaları kontrol edin.</li>
<li>Teklif stratejisini ve tarihleri kontrol edin.</li>
</ol>
<h2>Reklam yayında ama çok az gösterim alıyorsa ne olur?</h2>
<p>Reklam setinde “Öğrenme sınırlı” yazıyorsa Meta, reklam setinin teslimatı istikrarlı hâle getirmeye yetecek kadar sonuç alamadığını söylüyor demektir (<a href="https://www.facebook.com/business/help/269269737396981" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Bu durumda çözüm genellikle reklam setlerini birleştirmek, kitleyi genişletmek ya da daha sık gerçekleşen bir sonuç için optimize etmektir. Sık sık küçük düzenleme yapmak da öğrenmeyi baştan başlatabilir. Yeniden hedefleme reklam setleri burada sık görülen bir örnektir: son bir haftanın site ziyaretçilerinden oluşan bir liste, düzenli gösterim için fazla küçük kalabilir. Kitle büyüklüğünü ve süre ayarlarını [[post:yeniden-hedefleme|Meta yeniden hedefleme rehberimizde]] anlattık.</p>
<h2>Öne Çıkar ile verdiğim reklam neden gösterilmiyor?</h2>
<p>Öne Çıkar ile verilen reklamlar da aynı inceleme, ödeme ve bütçe kurallarına tabidir; ancak teslimatı ayrıntılı izleyecek araçlar sınırlıdır. Sorun tekrar ediyorsa [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi arasındaki farka]] bakmanızı öneririz.</p>
<h2>Ne zaman destek almalısınız?</h2>
<p>Bu listedeki her şey yerinde olduğu hâlde reklam gösterilmiyorsa sorun hesap düzeyinde olabilir. Hesabınıza birlikte bakmak isterseniz [[services|Meta reklam yönetimi hizmetimizi]] inceleyebilirsiniz; bu kontrolleri kendi hesabınızda öğrenmek isterseniz [[training|canlı Meta reklam eğitimimizde]] eğitmenle birlikte yapıyoruz.</p>
""",
    "faq": [
      ("Reklamım aktif ama neden gösterim almıyor?", "En sık sebepler reklamın hâlâ incelemede olması, reddedilmesi, ödeme sorunu, çok düşük bütçe, çok dar kitle, düşük teklif sınırı ve yanlış takvimdir. Teslimat sütunu sorunun hangisi olduğunu çoğu zaman gösterir."),
      ("Meta reklam incelemesi ne kadar sürer?", "Süre reklama ve yoğunluğa göre değişir. Reklam incelemedeyken düzenleme yapmak onu yeniden incelemeye gönderebileceği için beklemek daha doğrudur."),
      ("Reddedilen Meta reklamı için ne yapabilirim?", "Ret gerekçesini reklamın yanında ve Hesap Kalitesi ekranında okuyun. Reklamı politikaya uygun hâle getirin ya da kararın hatalı olduğunu düşünüyorsanız yeniden inceleme isteyin."),
      ("“Öğrenme sınırlı” reklamın gösterilmediği anlamına mı gelir?", "Hayır. Reklam yayındadır ama reklam seti teslimatı istikrarlı hâle getirmeye yetecek kadar sonuç alamıyordur. Setleri birleştirmek veya kitleyi genişletmek genellikle yardımcı olur."),
      ("Reklamda “Teslim edilmiyor” ne demek?", "Bir şeyin reklamın gösterilmesini engellediği anlamına gelir. Reklam Yöneticisi'nde durumun üzerine gelince gerekçe görünür: kapalı bir kampanya ya da reklam seti, altında aktif reklam olmaması, ret, ödeme sorunu veya geçmiş bir bitiş tarihi olabilir."),
      ("Reklam neden “Hazırlanıyor” durumunda kalıyor?", "Hazırlanıyor, reklamın incelemeyi geçtiği ve Meta'nın onu doğru teklif ve kitleyle eşleştirdiği anlamına gelir; yayının ilk saatlerinde normaldir. Uzun sürerse bütçenin, kitle büyüklüğünün ve teklif sınırının yeterli olup olmadığını kontrol edin."),
    ],
  },
  "en": {
    "slug": "facebook-ad-active-but-not-delivering",
    "title": "Why is my Facebook ad active but not delivering? 7 fixes",
    "desc": "Facebook ad active but no impressions? What Not delivering, Preparing and In review mean, plus a 7-step fix for payment, budget, audience, bids and schedule.",
    "answer": "If your Meta ad shows as active but gets no impressions, start with the Delivery column: the ad may be in review, rejected or restricted. If not, check in order your payment method, whether the budget is enough, whether the audience is too narrow, your bid cap, and the schedule and on/off status at campaign, ad set and ad level.",
    "body": """
<p>“The ad is live, it says active, but it hasn't had a single impression all day.” We get this message several times a week. An ad that gets impressions but no messages is a different problem, covered in our guide on [[post:mesaj-gelmiyor|why ads get impressions but no messages]]. This one is about the step before that: an ad that isn't delivering at all, or barely.</p>
<h2>How can you tell whether your ad is really running?</h2>
<p>In Ads Manager, the campaign, ad set and ad each have their own on/off switch, and all three must be on for the ad to run. Then read the <strong>Delivery</strong> column at each level: labels such as “In review”, “Rejected”, “Learning limited” or “Budget too low” usually point straight at the problem. Meta also has a dedicated troubleshooting guide for campaigns that slow down or stop (<a href="https://www.facebook.com/business/help/388669258876309" target="_blank" rel="noopener">Meta Business Help Center</a>).</p>
<h2>What does each delivery status mean?</h2>
<p>Before you change anything, read the exact status. Each one points to a different fix:</p>
<ul>
<li><strong>Active:</strong> the ad is approved and switched on. If it still gets no impressions, work through the 7 causes below.</li>
<li><strong>In review:</strong> Meta is still checking the ad. Wait, and avoid editing it.</li>
<li><strong>Preparing:</strong> the ad has passed review and Meta's delivery system is matching it to the right bid and audience. This is normal right after launch; it usually moves on once the ad gets its first impressions. Meta gives no fixed duration, and some advertisers report ads sitting in Preparing for several hours (<a href="https://www.jonloomer.com/qvt/what-the-preparing-status-means/" target="_blank" rel="noopener">Jon Loomer</a>). If it lasts that long, check the budget, audience and bid cap below.</li>
<li><strong>Scheduled:</strong> the ad is approved but its start date is in the future.</li>
<li><strong>Processing:</strong> Meta is applying a change you made. This usually takes minutes but can take up to a few hours (<a href="https://bir.ch/blog/meta-ad-status" target="_blank" rel="noopener">Birch</a>).</li>
<li><strong>Not delivering:</strong> something is stopping the ad. Hover over the status to see the reason. If it says there are no active ads or ad sets underneath, every ad below that level is switched off, deleted, rejected or still in review.</li>
<li><strong>Rejected:</strong> the ad doesn't meet Meta's advertising standards. See cause 2 below.</li>
<li><strong>Learning limited:</strong> the ad is running, but the ad set isn't getting enough results to stabilize. More on this further down.</li>
</ul>
<h3>What if it says “Not delivering” and there are no active ad sets?</h3>
<p>If the campaign shows Not delivering and the reason is that it has no active ad sets or ads, the problem isn't the campaign itself but the levels below it. The ad sets or ads may be switched off, deleted, rejected, still in review, or past their end date. Rather than toggling the campaign, open the Ad sets and Ads tabs and check each status one by one.</p>
<h2>Why is my ad not delivering? The 7 most common causes</h2>
<table>
<thead><tr><th>Cause</th><th>Where you see it</th><th>What to do</th></tr></thead>
<tbody>
<tr><td>1. Ad in review</td><td>Delivery: In review</td><td>Wait, and don't edit the ad meanwhile</td></tr>
<tr><td>2. Ad rejected or restricted</td><td>Delivery: Rejected, Account Quality</td><td>Read the policy reason, fix it or request a review</td></tr>
<tr><td>3. Payment issue</td><td>Billing and payments</td><td>Check the card or any unpaid balance</td></tr>
<tr><td>4. Budget too low</td><td>Delivery warning</td><td>Raise the budget or merge ad sets</td></tr>
<tr><td>5. Audience too narrow</td><td>Audience definition gauge</td><td>Review location and exclusions</td></tr>
<tr><td>6. Bid cap too low</td><td>Ad set bid strategy</td><td>Raise the cap or switch to lowest cost</td></tr>
<tr><td>7. Schedule or a switched-off level</td><td>Start and end dates</td><td>Check dates and that all three levels are on</td></tr>
</tbody>
</table>
<h3>1. The ad is still in review</h3>
<p>Every ad is reviewed against Meta's standards before it runs, and its status shows “In review” in the meantime (<a href="https://www.facebook.com/business/help/204798856225114" target="_blank" rel="noopener">Meta Business Help Center</a>). Review times vary. Editing the image, copy or targeting can send the ad back into review, so avoid rushed changes.</p>
<h3>2. The ad was rejected or the account is restricted</h3>
<p>Ads that don't meet the <a href="https://transparency.meta.com/policies/ad-standards/" target="_blank" rel="noopener">Meta Advertising Standards</a> are rejected and won't run. The reason appears next to the ad and in Account Quality. We list the most common rejection reasons and fixes in [[post:reddedildi|what to do when your Facebook ad is rejected]]. If the restriction is on the whole account rather than one ad, see our guide to a [[post:hesap-kisitlandi|restricted Facebook ad account]]. If you think the decision is wrong, you can request another review; Meta explains how it enforces ad policies and how appeals work (<a href="https://www.facebook.com/business/help/505720160452817" target="_blank" rel="noopener">Meta Business Help Center</a>).</p>
<h3>3. There's a payment problem</h3>
<p>If the card was declined or there's an unpaid balance, ads stop. Check Billing for warnings and confirm with your bank that the card allows online and international payments.</p>
<h3>4. The budget is too low for the result you chose</h3>
<p>Meta shows a “Budget too low” warning when the budget isn't enough for the optimization goal (<a href="https://www.facebook.com/business/help/1870791083202806" target="_blank" rel="noopener">Meta Business Help Center</a>). Splitting a small budget across many ad sets makes this worse, so try merging them first. To set the right budget from the start, see our guide on [[post:reklam-butcesi|how much to spend on Meta ads]].</p>
<h3>5. The audience is too narrow</h3>
<p>A tiny location, stacked interests and long exclusion lists can leave almost no one to show the ad to. For under-delivering campaigns, Meta suggests broadening the audience (<a href="https://www.facebook.com/business/help/1726703664294651" target="_blank" rel="noopener">Meta Business Help Center</a>). We show how to balance this for a local business in our [[post:anaokulu-rehber|guide to advertising a preschool to parents]].</p>
<h3>6. The bid cap or cost goal is too low</h3>
<p>If you use a bid cap and it sits below what it takes to win the auction, the ad may not be shown. Meta publishes best practices for bid caps (<a href="https://www.facebook.com/business/help/586282251886816" target="_blank" rel="noopener">Meta Business Help Center</a>). If you're unsure, start with the lowest cost strategy.</p>
<h3>7. The schedule, or one level is switched off</h3>
<p>The start date may be set in the future, the end date may have passed, or the ad schedule may be limited to certain hours. If the campaign is on but the ad set is off, the ad won't run either.</p>
<h2>A step-by-step checklist</h2>
<ol>
<li>Confirm the campaign, ad set and ad are all switched on.</li>
<li>Read the Delivery column at each level and hover over any warning.</li>
<li>Check Account Quality for rejections or restrictions.</li>
<li>Look for payment warnings in Billing.</li>
<li>Review the budget and the number of ad sets.</li>
<li>Check the audience definition, location radius and exclusions.</li>
<li>Check the bid strategy and the dates.</li>
</ol>
<h2>What if the ad is running but gets very few impressions?</h2>
<p>If the ad set says “Learning limited”, Meta is telling you it isn't getting enough results to stabilize delivery (<a href="https://www.facebook.com/business/help/269269737396981" target="_blank" rel="noopener">Meta Business Help Center</a>). The usual fixes are merging ad sets, broadening the audience or optimizing for a result that happens more often. Frequent small edits can also restart learning. Retargeting ad sets are a common case: a list of last week's website visitors can simply be too small to deliver much. We cover audience sizes and retention windows in our guide to [[post:yeniden-hedefleme|Facebook retargeting ads]].</p>
<h2>Why isn't my boosted post delivering?</h2>
<p>Boosted posts follow the same review, payment and budget rules, but you get fewer tools to see what's wrong. If it keeps happening, read our comparison of [[post:one-cikar|Boost vs Ads Manager]].</p>
<h2>When should you get help?</h2>
<p>If everything on this list checks out and the ad still won't run, the issue may be at account level. If you'd like us to look at it with you, see our [[services|Meta ads management service]]; if you'd rather learn these checks on your own account, we do them together in our [[training|live Meta ads training]].</p>
""",
    "faq": [
      ("Why is my Facebook ad active but not getting impressions?", "The most common causes are the ad still being in review, a rejection, a payment issue, a budget that's too low, an audience that's too narrow, a low bid cap or the wrong schedule. The Delivery column usually tells you which one it is."),
      ("How long does Meta ad review take?", "It varies by ad and by volume. Editing an ad while it's in review can send it back into review, so waiting is usually the better choice."),
      ("What can I do if my Meta ad is rejected?", "Read the reason next to the ad and in Account Quality. Bring the ad in line with the policy, or request another review if you think the decision was wrong."),
      ("Does “Learning limited” mean my ad isn't delivering?", "No. The ad is running, but the ad set isn't getting enough results to stabilize delivery. Merging ad sets or broadening the audience usually helps."),
      ("What does “Not delivering” mean on Facebook ads?", "It means something is stopping the ad from being shown. Hover over the status in Ads Manager to see the reason: a switched-off campaign or ad set, no active ads underneath, a rejection, a payment problem or an ended schedule."),
      ("Why does my ad say Preparing?", "Preparing means the ad passed review and Meta is matching it to the right bid and audience. It's normal right after launch. If it stays that way for many hours, check the budget, the audience size and any bid cap."),
      ("Why does my campaign say Not delivering with no active ad sets?", "The campaign has nothing underneath it that can run. Every ad set or ad below it is switched off, deleted, rejected, still in review or past its end date. Check the Ad sets and Ads tabs, fix or switch on at least one approved ad, and the campaign can start delivering."),
    ],
  },
},
{
  "key": "anaokulu-rehber",
  "date": "2026-11-27",
  "updated": "2027-01-01",
  "minutes": 6,
  "cat": ("Anaokulları", "Preschools"),
  "related": ["anaokulu", "mesaj-gelmiyor", "yeniden-hedefleme"],
  "tr": {
    "slug": "anaokulu-reklami-nasil-yapilir",
    "title": "Anaokulu reklamı nasıl yapılır? Adım adım Meta rehberi",
    "desc": "Anaokulu reklamı nasıl yapılır? Meta'da hedef seçimi, okul çevresi lokasyonu, veli kitlesi, veliye yazılmış örnek reklam metinleri ve mesaj akışı adım adım.",
    "answer": "Anaokulu reklamı yapmak için Meta Reklam Yöneticisi'nde önce sonucu seçin (mesaj veya form), lokasyonu okulun çevresiyle sınırlayın, yaşa ve bölgeye dayalı yetişkin bir veli kitlesi kurun ve gerçek okul görselleriyle iki üç kreatif hazırlayın. Yayından önce gelen mesajlara hızlı dönecek bir akış kurun, ilk haftalarda sonuçları ölçüp bütçeyi işe yarayan reklama kaydırın.",
    "body": """
<p>“Anaokulumuz için reklam vermek istiyoruz ama nereden başlayacağımızı bilmiyoruz.” Bu cümleyi her kayıt döneminde duyuyoruz. Bu yazıda bir anaokulu reklamını Meta Reklam Yöneticisi'nde sıfırdan nasıl kurduğumuzu adım adım anlatıyoruz. Stratejinin genel çerçevesini merak ediyorsanız önce [[post:anaokulu|anaokulu reklamlarında doğru veliye ulaşmanın 4 kuralı]] yazımıza göz atabilirsiniz; burada işin uygulama tarafına odaklanıyoruz.</p>
<h2>Veliye yönelik anaokulu reklamı neden farklıdır?</h2>
<p>Bir anaokulu reklamında karar veren kişi çocuk değil, velidir; veli de okulu seçmeden önce güven, yakınlık ve iletişim kolaylığına bakar. Bu yüzden anaokulu reklamlarında üç şey öne çıkar:</p>
<ul>
<li><strong>Yakınlık:</strong> Veli her gün okula gidip gelecek. Reklamı geniş bir şehre değil, okulun çevresine göstermek bütçeyi gerçek adaylara harcatır.</li>
<li><strong>Güven:</strong> Stok görsel yerine gerçek sınıf, gerçek öğretmen ve gerçek etkinlik görüntüleri velinin “burayı görmek istiyorum” demesini kolaylaştırır.</li>
<li><strong>Kolay ilk adım:</strong> Veliden hemen kayıt beklemek yerine mesaj, form ya da tanışma ziyareti gibi küçük bir adım istemek daha doğaldır.</li>
</ul>
<p>Aşağıdaki adımların hepsi bu üç ilkeye hizmet ediyor.</p>
<h2>Reklama başlamadan önce neler hazır olmalı?</h2>
<p>Kurulumdan önce üç konuyu netleştirmek, sonradan bütçe kaybını önler:</p>
<ul>
<li><strong>Hesaplar:</strong> Okulun Facebook sayfası ve İnstagram hesabı aynı Meta işletme hesabına bağlı olmalı, reklam hesabında ödeme yöntemi tanımlı olmalı. Mesajları WhatsApp'tan almak istiyorsanız WhatsApp Business numaranızı da sayfanıza bağlayın.</li>
<li><strong>Teklif:</strong> “Kayıtlarımız başladı” tek başına zayıf bir mesajdır. Tanışma ziyareti, deneme günü ya da açık kapı etkinliği gibi velinin bugün atabileceği somut bir adım belirleyin.</li>
<li><strong>Cevap planı:</strong> Gelen mesajlara kim, hangi saatlerde dönecek? Reklamı bu soru cevaplanmadan açmayın.</li>
</ul>
<h2>Anaokulu reklamı adım adım nasıl kurulur?</h2>
<ol>
<li><strong>Kampanya hedefini seçin.</strong> Velilerin WhatsApp, Messenger ya da İnstagram'dan yazmasını istiyorsanız Etkileşim hedefinde mesaj seçeneğini, bilgi formu toplamak istiyorsanız Potansiyel Müşteri hedefini seçin; WhatsApp tarafının kurulumunu [[post:whatsapp-reklami|WhatsApp reklamı nasıl yapılır]] yazımızda ayrıca anlattık. Mesaj reklamları, tıklayan kişiyi doğrudan işletmenizle bir sohbete götürür (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-messenger" target="_blank" rel="noopener">Meta for Developers</a>); form reklamları ise kişinin bilgi almak için hızlıca kayıt bırakmasını sağlar (<a href="https://www.facebook.com/business/help/761812391313386" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>).</li>
<li><strong>Lokasyonu okulun çevresiyle sınırlayın.</strong> Konumu şehir olarak değil, okul adresine iğne bırakarak seçin. Meta, bir noktanın çevresinde 1 ile 80 kilometre arasında yarıçap tanımlamaya izin verir (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). Çoğu anaokulu için velinin her gün rahatça ulaşabileceği birkaç kilometre yeterlidir; servis güzergâhınız varsa onu da hesaba katın.</li>
<li><strong>Veli kitlesini yaşa ve bölgeye göre kurun.</strong> Okul öncesi çağda çocuğu olan velilerin yaş aralığını kendi kayıt verinize bakarak belirleyin. Ayrıntılı hedeflemedeki “ebeveyn” türü seçeneklere tek başına güvenmeyin: Meta bu listeyi zaman zaman daraltıyor; örneğin hassas konularla ilgili seçenekleri 19 Ocak 2022'den itibaren kaldırdı (<a href="https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/" target="_blank" rel="noopener">Meta for Developers</a>). Advantage+ kitle açıkken Meta, performansı artıracağını öngördüğünde yaş ve cinsiyet önerilerinizin dışına da çıkabilir (<a href="https://www.facebook.com/business/help/273363992030035" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>); bu yüzden asıl sınırı lokasyonla çizin.</li>
<li><strong>Bütçeyi az sayıda reklam setinde toplayın.</strong> Küçük bir bütçeyi beş altı reklam setine bölmek, her birinde yeterli veri birikmesini zorlaştırır. Başlangıçta tek kampanya, tek reklam seti ve birkaç reklamla ilerlemek daha sağlıklıdır. Test bütçesini nasıl hesapladığımızı [[post:reklam-butcesi|Meta reklam bütçesi ne kadar olmalı]] rehberimizde anlattık.</li>
<li><strong>İki üç kreatif hazırlayın.</strong> Gerçek sınıf fotoğrafları, öğretmenin kendini tanıttığı kısa bir video ve izin alınmış bir veli yorumu stok görsellerden çok daha güven verir. Çocukların yüzünün göründüğü içeriklerde mutlaka velilerden yazılı izin alın.</li>
<li><strong>Metni ve butonu tek bir adıma bağlayın.</strong> İlk satırda okulun yeri ve farkı, ardından teklif, sonra “Mesaj gönderin” ya da “Ziyaret planlayın” gibi tek bir çağrı olsun. Görsel, metin ve buton aynı şeyi söylemeli.</li>
<li><strong>Mesaj akışını hazırlayın.</strong> Otomatik karşılama mesajı, sık sorulan sorulara hazır cevaplar ve “Fiyatınız nedir?” sorusuna ziyaret davetiyle dönen bir şablon hazırlayın. Akış kurulmadan açılan reklamlar sık sık [[post:mesaj-gelmiyor|gösterim alıp mesaj getirmeyen reklamlar]] listesine girer.</li>
<li><strong>Yayına alın ve ilk haftayı izleyin.</strong> İlk günlerde sonuçlar dalgalı olabilir. Bir haftanın sonunda mesaj ya da form başına maliyeti, gelen mesajların kalitesini ve kaç ziyarete dönüştüğünü birlikte değerlendirin.</li>
</ol>
<h2>Veliye yönelik anaokulu reklam metni nasıl yazılır? Örnekler</h2>
<p>Veliler akışı hızlı kaydırır; reklam metninin ilk satırı, okulun nerede olduğunu ve velinin bugün atabileceği adımı söylemelidir. Meta'nın en iyi uygulama önerisine göre ana metin en fazla 1–3 satır olmalı; çoğu reklam alanı için önerilen ana metin uzunluğu 125 karakterdir ve bunu aşan metin kısaltılarak gösterilebilir (<a href="https://www.jonloomer.com/qvt/recommended-ad-copy-length/" target="_blank" rel="noopener">Jon Loomer, Meta'nın önerisini aktarıyor</a>). Bu yüzden en önemli bilgiyi ilk cümleye koyuyoruz. Aşağıdaki örnekleri kendi okulunuzun bilgileriyle uyarlayabilirsiniz:</p>
<table>
<thead><tr><th>Reklamın amacı</th><th>Örnek ana metin</th><th>Buton</th></tr></thead>
<tbody>
<tr><td>Mesaj (kayıt dönemi)</td><td>“[Semt]'e 5 dakika uzaklıkta, bahçeli anaokulumuzda 2027 kayıtları başladı. Bu hafta okulu gezmek için bize yazın.”</td><td>Mesaj gönder</td></tr>
<tr><td>Form (açık kapı günü)</td><td>“Cumartesi açık kapı günümüzde öğretmenlerimizle tanışın, sınıfları görün. Numaranızı bırakın, size yer ayıralım.”</td><td>Kaydol</td></tr>
<tr><td>Hatırlatma (daha önce yazan veliler)</td><td>“Karar vermeden önce bir sabahı bizimle geçirin: deneme gününde çocuğunuz gerçek bir sınıf gününü yaşasın.”</td><td>Şimdi rezervasyon yap</td></tr>
</tbody>
</table>
<p>Bu örneklerde ortak olan üç şey var: yer bilgisi, somut bir teklif ve tek bir çağrı. Metinde gösteremeyeceğiniz iddialardan (“şehrin en iyi okulu” gibi) ve kesin sonuç vaadinden kaçının; veli, okulu ziyaret ettiğinde reklamda okuduğunu görmelidir. Üçüncü satırdaki hatırlatma reklamı, size yazmış ya da sitenizi gezmiş ama ziyarete gelmemiş velilere gösterilir; bu kitleyi nasıl kurduğumuzu [[post:yeniden-hedefleme|Meta'da yeniden hedefleme rehberimizde]] anlattık.</p>
<h2>Mesaj reklamı mı, form reklamı mı?</h2>
<p>İkisi de işe yarar; seçim, okulunuzun veliyle nasıl konuşmak istediğine bağlıdır:</p>
<table>
<thead><tr><th></th><th>Mesaj reklamı</th><th>Form reklamı</th></tr></thead>
<tbody>
<tr><td>Veli ne yapar?</td><td>WhatsApp, Messenger veya İnstagram'dan yazar</td><td>Adını ve telefonunu bırakır</td></tr>
<tr><td>Güçlü yanı</td><td>Anında sohbet, soruları hemen cevaplama</td><td>Kayıtları düzenli bir listede toplama</td></tr>
<tr><td>Dikkat edilecek nokta</td><td>Mesajlara hızlı dönülmeli</td><td>Formu bırakanı kısa sürede aramak gerekir</td></tr>
<tr><td>Kime uygun?</td><td>Mesajlara gün içinde dönebilen okullar</td><td>Telefonla geri dönüş yapan okullar</td></tr>
</tbody>
</table>
<p>Form reklamını seçtiyseniz form türünü, eleme sorularını ve gelen kayıtların takibini [[post:form-reklami|Meta form reklamı nasıl yapılır]] yazımızda adım adım anlattık.</p>
<h2>Reklamın işe yarayıp yaramadığını nasıl anlarsınız?</h2>
<p>Gösterim ve beğeni sayısı tek başına bir şey söylemez. Biz anaokulu hesaplarında şu sırayla bakıyoruz: mesaj ya da form başına maliyet, gelen mesajların kaçının gerçek veli olduğu, kaçının ziyarete geldiği ve sonunda kaçının kayıt olduğu. İki görsel veya iki metin arasında kararsızsanız Meta'nın <a href="https://www.facebook.com/business/help/1738164643098669" target="_blank" rel="noopener">A/B testi</a> aracıyla aynı bütçeyi ikiye bölüp hangisinin daha iyi sonuç verdiğini görebilirsiniz.</p>
<h2>“Öne Çıkar” butonu yeterli olur mu?</h2>
<p>Tek bir gönderiyi çevrenizde daha çok kişiye göstermek için yeterli olabilir; ama hedef seçimi, test ve ölçüm seçenekleri sınırlıdır. Kayıt dönemi boyunca düzenli veli mesajı istiyorsanız kurulumu Reklam Yöneticisi'nde yapmanızı öneririz. Farkı [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi karşılaştırmamızda]] anlattık.</p>
<h2>Google Ads de kullanmalı mıyım?</h2>
<p>Meta reklamları, henüz okul aramaya başlamamış velilere sizi tanıtır. Google Arama reklamları ise “yakınımdaki anaokulu” gibi aramaları yapan veliyi yakalar; orada da hedef bölgeyi konum ayarıyla sınırlayabilirsiniz (<a href="https://support.google.com/google-ads/answer/1722043?hl=tr" target="_blank" rel="noopener">Google Ads Yardım</a>). Bütçeniz sınırlıysa önce bir kanalı doğru kurup ölçmek, iki kanala yarım yamalak başlamaktan daha verimlidir. Google tarafının kurulumunu [[post:anaokulu-google|anaokulu için Google Ads rehberimizde]] ayrıca anlattık.</p>
<h2>Bu kurulumu kim yapmalı?</h2>
<p>Okulunuzda reklamlara düzenli zaman ayırabilecek biri varsa bu adımları kendiniz uygulayabilirsiniz; [[training|canlı Meta reklam eğitimimizde]] kurulumu kendi hesabınızda, eğitmenle birlikte yapıyoruz. Bu işi tamamen devretmek isterseniz [[services|anaokulları için Meta reklam yönetimi]] hizmetimizle hesabınızı birlikte değerlendirebiliriz.</p>
""",
    "faq": [
      ("Anaokulu reklamı için hangi kampanya hedefi seçilmeli?", "Velilerin yazmasını istiyorsanız Etkileşim hedefinde mesaj seçeneğini, bilgi formu toplamak istiyorsanız Potansiyel Müşteri hedefini seçin. Bilinirlik hedefi mesaj veya form için optimize etmez."),
      ("Anaokulu reklamında lokasyon yarıçapı ne kadar olmalı?", "Meta 1 ile 80 kilometre arasında yarıçap tanımlamaya izin verir. Çoğu anaokulu için velinin her gün ulaşabileceği birkaç kilometre yeterlidir; servis güzergâhı varsa ona göre genişletilebilir."),
      ("Anaokulu reklamında çocuk fotoğrafı kullanılabilir mi?", "Çocukların yüzünün göründüğü her içerik için velilerden yazılı izin alınmalıdır. İzin yoksa sınıf ortamı, öğretmen tanıtımı ve etkinlik detayları gibi yüz göstermeyen içerikler tercih edilmelidir."),
      ("Anaokulu reklamı nasıl yapılır, kısaca?", "Meta Reklam Yöneticisi'nde mesaj veya form hedefini seçin, lokasyonu okulun çevresiyle sınırlayın, veli yaş aralığına göre bir kitle kurun, gerçek okul görselleriyle iki üç reklam hazırlayın ve gelen mesajlara hızlı dönecek bir akış kurduktan sonra yayına alın."),
      ("Anaokulu reklam metninde ne yazmalı?", "İlk satırda okulun yeri ve farkı, ardından tanışma ziyareti ya da açık kapı günü gibi somut bir teklif ve tek bir çağrı olmalı. Meta'nın önerisine göre ana metni 1–3 satırda tutmak, metnin kısaltılmadan okunmasını kolaylaştırır."),
      ("Anaokulu reklamı kimlere gösterilmeli?", "Okulun çevresinde, okul öncesi çağda çocuğu olabilecek yaş aralığındaki yetişkinlere. Asıl sınırı lokasyonla çizin; size daha önce yazmış ya da sitenizi gezmiş velilere ayrıca hatırlatma reklamı gösterebilirsiniz."),
      ("Anaokulu reklamına ne zaman başlamalı?", "Kayıt döneminden birkaç hafta önce tanıtım içerikleriyle başlayıp kayıt döneminde mesaj ve form kampanyalarına ağırlık vermek, bütçeyi son haftaya sıkıştırmaktan daha verimlidir."),
    ],
  },
  "en": {
    "slug": "how-to-advertise-to-parents",
    "title": "Ads for parents: how to advertise to parents, with examples",
    "desc": "How to advertise to parents on Facebook and Instagram: the right objective, school-area targeting, ad copy examples for parents and a step-by-step setup.",
    "answer": "To advertise to parents, set up a Meta Ads Manager campaign optimized for messages or leads, limit the location to a radius around your school, build an adult audience by age and area rather than relying on “parent” interests, and run two or three ads with real school photos and video. Make sure someone answers messages quickly, then shift budget to the ad that brings visits.",
    "body": """
<p>“We want to run ads for our preschool, but we don't know where to start.” We hear this every enrollment season. This guide walks through how we set up school advertising to parents in Meta Ads Manager, step by step. If you want the bigger picture first, read our [[post:anaokulu|4 rules for reaching the right parents with preschool ads]]; here we focus on the hands-on setup.</p>
<h2>What makes ads for parents different?</h2>
<p>When you advertise a preschool, daycare or any family service, the person deciding is the parent, and parents weigh trust, distance and how easy it is to get in touch before they choose. That is why good ads for parents lean on three things:</p>
<ul>
<li><strong>Proximity:</strong> parents will make the trip every day. Showing your ads around your location, not across a whole city, spends the budget on realistic families.</li>
<li><strong>Trust:</strong> real classrooms, real teachers and real activities do more than stock photos to make a parent think “I'd like to see this place.”</li>
<li><strong>An easy first step:</strong> instead of asking for an enrollment straight away, ask for a message, a form or a visit.</li>
</ul>
<p>Every step below serves one of these three principles.</p>
<h2>What should be ready before you advertise to parents?</h2>
<p>Sorting out three things before launch saves budget later:</p>
<ul>
<li><strong>Accounts:</strong> your school's Facebook Page and Instagram account connected to the same Meta business account, with a payment method on the ad account. If you want messages on WhatsApp, connect your WhatsApp Business number to the Page too.</li>
<li><strong>Offer:</strong> “Enrollment is open” is a weak message on its own. Give parents a concrete next step: a school tour, a trial day or an open house.</li>
<li><strong>Reply plan:</strong> who answers messages, and when? Don't launch until you know.</li>
</ul>
<h2>How do you set up ads for parents, step by step?</h2>
<ol>
<li><strong>Choose the objective.</strong> If you want parents to write to you on WhatsApp, Messenger or Instagram, use the Engagement objective with messages; to collect inquiry forms, use Leads; we cover the WhatsApp setup in detail in [[post:whatsapp-reklami|how to set up click-to-WhatsApp ads]]. Messaging ads take the person who clicks straight into a conversation with your business (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/ad-creative/messaging-ads/click-to-messenger" target="_blank" rel="noopener">Meta for Developers</a>), while lead ads let people sign up for information in a few taps (<a href="https://www.facebook.com/business/help/761812391313386" target="_blank" rel="noopener">Meta Business Help Center</a>).</li>
<li><strong>Limit the location to your school's area.</strong> Drop a pin on your school's address instead of choosing a whole city. Meta lets you set a radius of 1 to 80 kilometers (0.63 to 50 miles) around a point (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). For most preschools, the few kilometers parents can travel daily is enough; widen it only if you run a bus route.</li>
<li><strong>Target parents by age and area, not fragile interests.</strong> Use your own enrollment data to choose the age range of parents with preschool-age children. Don't rely on “parent” detailed targeting options alone: Meta trims that list from time to time, for example removing options tied to sensitive topics from January 19, 2022 (<a href="https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/" target="_blank" rel="noopener">Meta for Developers</a>). With Advantage+ audience on, Meta may also go beyond your age and gender suggestions when it expects better performance (<a href="https://www.facebook.com/business/help/273363992030035" target="_blank" rel="noopener">Meta Business Help Center</a>), so let location do the real limiting.</li>
<li><strong>Keep the budget in few ad sets.</strong> Splitting a small budget across five or six ad sets makes it hard for any of them to gather enough data. Start with one campaign, one ad set and a few ads. We explain how we size a test budget in [[post:reklam-butcesi|how much to spend on Meta ads]].</li>
<li><strong>Prepare two or three creatives.</strong> Real classroom photos, a short video of a teacher introducing herself and a parent review (shared with permission) build far more trust than stock images. Get written consent from parents for any content showing children's faces.</li>
<li><strong>Tie copy and button to one action.</strong> Lead with where the school is and what makes it different, then the offer, then a single call to action such as “Send message” or “Book a visit”.</li>
<li><strong>Set up your message flow.</strong> Prepare a greeting, saved replies for common questions and a reply to “What's your price?” that invites parents to visit. Without this, campaigns often end up among [[post:mesaj-gelmiyor|ads that get impressions but no messages]].</li>
<li><strong>Launch and watch the first week.</strong> Early results can swing. After a week, look at cost per message or lead, the quality of conversations and how many turn into visits.</li>
</ol>
<h2>What do good ads for parents look like? Examples</h2>
<p>Parents scroll fast, so the first line of your ad should say where the school is and what parents can do today. Meta's best-practice advice is to keep primary text to one to three lines; the recommended primary text length for most placements is 125 characters, and longer text may be truncated (<a href="https://www.jonloomer.com/qvt/recommended-ad-copy-length/" target="_blank" rel="noopener">Jon Loomer, quoting Meta</a>). That is why we put the key detail in the opening sentence. Adapt these examples of advertising to parents with your own school's details:</p>
<table>
<thead><tr><th>Ad goal</th><th>Example primary text</th><th>Button</th></tr></thead>
<tbody>
<tr><td>Messages (enrollment season)</td><td>“A preschool with a garden, 5 minutes from [neighborhood]. Fall enrollment is open: message us to book a tour this week.”</td><td>Send message</td></tr>
<tr><td>Leads (open house)</td><td>“Meet our teachers and see the classrooms at Saturday's open house. Leave your number and we'll save you a spot.”</td><td>Sign up</td></tr>
<tr><td>Reminder (parents who already engaged)</td><td>“Still deciding? Spend a morning with us: on a trial day your child joins a real class.”</td><td>Book now</td></tr>
</tbody>
</table>
<p>All three share a location, a concrete offer and a single call to action. Avoid claims you can't back up, such as “the best school in town”, and never promise outcomes; when parents visit, they should find what the ad described. The reminder ad in the last row goes to parents who messaged you or visited your site but didn't book a visit; we show how to build that audience in [[post:yeniden-hedefleme|our guide to Facebook retargeting ads]].</p>
<h2>Messaging ads or lead ads?</h2>
<p>Both work; the choice depends on how your school prefers to talk to parents:</p>
<table>
<thead><tr><th></th><th>Messaging ads</th><th>Lead ads</th></tr></thead>
<tbody>
<tr><td>What the parent does</td><td>Writes on WhatsApp, Messenger or Instagram</td><td>Leaves a name and phone number</td></tr>
<tr><td>Strength</td><td>Instant conversation, quick answers</td><td>Inquiries collected in one tidy list</td></tr>
<tr><td>Watch out for</td><td>Replies must be fast</td><td>Call people back promptly</td></tr>
<tr><td>Best for</td><td>Schools that can reply during the day</td><td>Schools that follow up by phone</td></tr>
</tbody>
</table>
<p>If you go with lead ads, we cover form types, qualifying questions and lead follow-up in [[post:form-reklami|how to set up Facebook lead ads with instant forms]].</p>
<h2>How do you know if your parent advertising works?</h2>
<p>Impressions and likes alone say little. In preschool accounts we look, in order, at cost per message or lead, how many conversations are real parents, how many book a visit and how many enroll. Torn between two images or two headlines? Meta's <a href="https://www.facebook.com/business/help/1738164643098669" target="_blank" rel="noopener">A/B testing</a> splits the same budget so you can see which performs better.</p>
<h2>Is the Boost button enough?</h2>
<p>It can be enough to show one post to more people nearby, but its objective, testing and measurement options are limited. For steady messages from parents across enrollment season, we recommend setting up in Ads Manager. We explain the difference in [[post:one-cikar|Boost post vs Ads Manager]].</p>
<h2>Should preschools use Google Ads too?</h2>
<p>Meta ads introduce your school to parents who haven't started searching yet. Google Ads for preschools catch parents who are already searching for things like “preschool near me”, and you can restrict them to your area with location targeting as well (<a href="https://support.google.com/google-ads/answer/1722043?hl=en" target="_blank" rel="noopener">Google Ads Help</a>). On a tight budget, setting up and measuring one channel properly beats starting two halfway. We walk through the Google side in [[post:anaokulu-google|our Google Ads setup guide for preschools]].</p>
<h2>Who should run the setup?</h2>
<p>If someone at your school can give ads regular attention, you can follow these steps yourself; in our [[training|live Meta ads training]] we build the campaign on your own account with an instructor. If you'd rather hand it off, our [[services|Meta ads management for preschools]] starts with a review of your account.</p>
""",
    "faq": [
      ("What's the best Meta ad objective for advertising to parents?", "Use Engagement with messages if you want parents to write to you, or Leads to collect inquiry forms. The Awareness objective does not optimize for messages or forms."),
      ("What radius should a preschool use when targeting parents with ads?", "Meta allows a radius of 1 to 80 km (0.63 to 50 miles). For most preschools, the few kilometers parents can travel daily is enough; widen it only if you offer transport."),
      ("Can I use photos of children in preschool ads?", "Only with written consent from parents for any content showing children's faces. Without it, use classroom spaces, teacher introductions and activity details that don't show faces."),
      ("What are ads for parents?", "Ads for parents are campaigns aimed at mothers and fathers who decide for their children, such as preschool, daycare or after-school ads. On Facebook and Instagram they work best when limited to the area around your location, built on real photos and tied to one easy action like sending a message."),
      ("Can you still target parents on Facebook?", "You can reach parents, but don't rely on “parent” detailed targeting options alone: Meta has removed some detailed targeting options over time, and with Advantage+ audience it may go beyond your suggestions. Location and age range, set from your own enrollment data, do most of the real limiting."),
      ("What should ad copy for parents say?", "Open with where you are and what makes you different, then a concrete offer such as a tour or open house, then one call to action. Meta recommends keeping primary text to one to three lines, about 125 characters for most placements, so the message isn't cut off."),
      ("What is the best way to advertise to parents?", "Run Meta ads limited to the area around your location, optimized for messages or leads, with real photos and one clear next step. Add reminder ads for parents who already messaged you or visited your site, and use Google search ads to catch parents who are actively searching."),
      ("When should a preschool start advertising to parents?", "Start a few weeks before enrollment season with introductory content, then shift to message and lead campaigns during enrollment rather than squeezing the budget into the final week."),
    ],
  },
},
{
  "key": "mesaj-gelmiyor",
  "date": "2026-10-28",
  "updated": "2026-12-11",
  "minutes": 5,
  "cat": ("Meta Reklamları", "Meta Ads"),
  "related": ["gosterilmiyor", "one-cikar", "yeniden-hedefleme"],
  "tr": {
    "slug": "reklam-gosterim-aliyor-mesaj-gelmiyor",
    "title": "Reklamınız gösterim alıyor ama mesaj gelmiyor mu? 5 olası sebep",
    "desc": "Meta reklamlarında yüksek gösterime rağmen mesaj gelmemesinin en yaygın 5 sebebi: yanlış kampanya hedefi, geniş kitle, net olmayan teklif, kreatif kopukluğu ve geç dönüş.",
    "answer": "Meta reklamınız çok gösterim alıp mesaj getirmiyorsa sorun çoğu zaman bütçe değil kurgudur. En sık 5 sebep: kampanya hedefinin “Mesajlar” yerine bilinirlik ya da etkileşim seçilmesi, gereksiz geniş kitle, net olmayan teklif, görselle metnin farklı şeyler anlatması ve gelen mesajlara geç dönülmesi.",
    "body": """
<p>Reklam panelinde binlerce gösterim görüyorsunuz ama telefon çalmıyor, DM kutusu sessiz. Bu tabloyu neredeyse her yeni hesapta görüyoruz. İyi haber şu: sorun genellikle bütçede değil, [[services|Meta reklam]] kurgusunun bir halkasında.</p>
<h2>1. Kampanya hedefi doğru mu?</h2>
<p>“Bilinirlik” ya da “Etkileşim” hedefiyle açılan bir reklam, Meta'ya “beni çok kişiye göster” der. Mesaj istiyorsanız hedefi <strong>Etkileşim → Mesajlar</strong> veya <strong>Potansiyel Müşteri</strong> olarak seçmelisiniz. Meta, seçtiğiniz eylemi yapma ihtimali yüksek kişileri arar. Bu fark, [[post:one-cikar|Öne Çıkar ile Reklam Yöneticisi]] arasındaki farkın da temelidir.</p>
<h2>2. Kitle çok mu geniş?</h2>
<p>Yerel bir işletmeyseniz tüm şehre değil, gerçekten hizmet verdiğiniz bölgeye reklam vermelisiniz. Gereksiz geniş bir lokasyon ucuz ama ilgisiz gösterim demektir. Bu kuralın en net görüldüğü alan [[post:anaokulu|anaokulu reklamları]]dır.</p>
<h2>3. Teklifiniz net mi?</h2>
<p>“Kaliteli hizmet” bir teklif değildir. Kullanıcı reklama baktığında üç saniyede şunu anlamalı: Ne kazanacağım ve neden şimdi yazmalıyım? [[contact|Ücretsiz ön görüşme]], sınırlı kontenjan ya da net bir fiyat aralığı bu soruya cevap verir.</p>
<h2>4. Görsel ve metin aynı şeyi mi anlatıyor?</h2>
<p>Görsel bir şey vaat edip metin başka bir şey anlatıyorsa kullanıcı kaydırıp geçer. Görsel, başlık ve metin tek bir fikri anlatmalı.</p>
<h2>5. Gelen mesajlara ne kadar hızlı dönüyorsunuz?</h2>
<p>Reklam işini yaptıysa top artık sizdedir. Saatler sonra dönülen bir mesaj çoğu zaman kaybedilmiş bir müşteridir. Otomatik karşılama mesajı ve hazır cevaplar bu açığı kapatır.</p>
<h2>Önce neyi kontrol etmeli?</h2>
<p>Sırasıyla hedefi, kitleyi ve teklifi kontrol edin. Reklamınız hiç gösterim almıyorsa sorun başka bir yerdedir; o durum için [[post:gosterilmiyor|reklam aktif ama gösterilmiyorsa bakılacak 7 sebebi]] anlattık. Hangisinin aksadığından emin değilseniz hesabınıza birlikte bakabiliriz; kendi hesabınızda öğrenmek isterseniz [[training|canlı Meta reklam eğitimimiz]] tam bu sorular üzerine kurulu.</p>
""",
    "faq": [
      ("Meta reklamında mesaj almak için hangi kampanya hedefi seçilmeli?", "Mesaj almak için Etkileşim hedefi altında Mesajlar seçeneği, form toplamak için Potansiyel Müşteri hedefi seçilmelidir. Bilinirlik hedefi mesaj için optimize etmez."),
      ("Reklam çok gösterim alıyor ama tıklama yoksa ne yapmalıyım?", "Önce kitlenin hizmet verdiğiniz bölge ve profille uyumlu olduğunu, ardından teklifin ve görselin ilk üç saniyede anlaşılır olduğunu kontrol edin."),
    ],
  },
  "en": {
    "slug": "ad-gets-impressions-but-no-messages",
    "title": "Facebook ad getting impressions but no clicks? 8 fixes",
    "desc": "Facebook ad getting impressions but no clicks or messages? Check these 8 fixes in order: objective, audience, placements, offer, creative and message setup.",
    "answer": "If your Meta ad gets lots of impressions but no messages, the problem is usually the setup, not the budget. Check the campaign objective first (Messages or Leads, not Awareness), then the audience and placements, then whether the offer is clear and the visual and copy match. Finally make sure the message button actually reaches you and that you reply quickly.",
    "body": """
<p>You see thousands of impressions in Ads Manager, yet the phone stays quiet and your DMs are empty. We see this in almost every new account. The good news: the problem is usually not the budget, but one link in your [[services|Meta ads]] setup. Below are the 8 places we check, in the order we check them.</p>
<h2>Which numbers should you look at first?</h2>
<p>Impressions alone don't tell you much. In Ads Manager, add these columns next to them:</p>
<ul>
<li><strong>Link clicks and CTR:</strong> are people interested enough to tap? A very low click-through rate points to the audience, the offer or the creative.</li>
<li><strong>Messaging conversations started:</strong> for message ads, this is the result that matters. Clicks with no conversations usually point to the message setup or the offer.</li>
<li><strong>Frequency:</strong> how many times the same person saw the ad. If it keeps climbing while results stay flat, the same small group is seeing it again and again.</li>
</ul>
<p>Where the numbers drop off tells you which of the checks below to start with.</p>
<h2>1. Is the campaign objective right?</h2>
<p>An ad running on “Awareness” or “Engagement” tells Meta “show me to lots of people”. If you want messages, choose <strong>Engagement → Messages</strong> or <strong>Leads</strong>. Meta then looks for people likely to take that action. This is also the core of the difference between [[post:one-cikar|Boost and Ads Manager]].</p>
<h2>2. Is the audience too broad, or in the wrong place?</h2>
<p>If you're a local business, advertise to the area you actually serve, not the whole city. An oversized location means cheap but irrelevant impressions. Nowhere is this clearer than in [[post:anaokulu|preschool ads]]. Also check the location option: people living in or recently in your area is usually a better fit for a local business than anyone who shows interest in it.</p>
<h2>3. Are your placements eating the budget?</h2>
<p>Open the breakdown by placement. If most impressions come from a placement where almost nobody clicks or writes, such as some in-app or partner placements, the ad looks busy without reaching real prospects. Compare the cost per result for each placement before you change anything, and only remove placements that clearly don't perform.</p>
<h2>4. Is your offer clear?</h2>
<p>“Quality service” is not an offer. Within three seconds people should know what they get and why they should message now. A [[contact|free consultation]], limited spots or a clear price range answers that.</p>
<h2>5. Do the visual and the copy say the same thing?</h2>
<p>If the visual promises one thing and the text says another, people scroll past. Image, headline and copy should tell one single idea. Real photos of your place and your team usually earn more trust than stock images.</p>
<h2>6. Does the message button actually reach you?</h2>
<p>Tap your own ad and send a test message. Check that it opens the right destination (WhatsApp, Instagram or Messenger), that the WhatsApp number connected to the ad is the one you actually use, and that the greeting and quick questions make sense. A broken or confusing first step loses people who were ready to write.</p>
<h2>7. How fast do you reply?</h2>
<p>Once the ad has done its job, the ball is in your court. A message answered hours later is often a lost customer. An automatic greeting and saved replies close that gap.</p>
<h2>8. Are you following up with people who showed interest?</h2>
<p>Many people see the ad, visit your profile or website, and leave without writing. A small retargeting campaign aimed at them is often cheaper than finding new people. We explain how to set one up in our guide to [[post:yeniden-hedefleme|Facebook retargeting ads]].</p>
<h2>What should you check first?</h2>
<p>Check the objective, then the audience and placements, then the offer and the message setup. If your ad gets no impressions at all, the problem lies elsewhere; see [[post:gosterilmiyor|7 reasons an active Meta ad isn't delivering]]. Not sure which one is off? We can look at your account together, or you can learn it on your own account in our [[training|live Meta ads training]], built around exactly these questions.</p>
""",
    "faq": [
      ("Which campaign objective should I use to get messages from Meta ads?", "Use Engagement with the Messages option to get messages, or the Leads objective to collect forms. The Awareness objective does not optimize for messages."),
      ("My ad gets impressions but no clicks — what should I do?", "First check that the audience matches the area and profile you serve, then make sure the offer and visual are clear within the first three seconds."),
      ("My ad gets clicks but no messages — why?", "Usually the step after the click is the problem: the message button opens the wrong place, the greeting is confusing, or the offer isn't strong enough to make people write. Send yourself a test message from the ad to check."),
      ("Should I increase the budget if my ad gets no messages?", "Not yet. More budget on a setup that doesn't bring messages usually means more impressions without more results. Fix the objective, audience, offer and message flow first, then scale."),
    ],
  },
},
{
  "key": "one-cikar",
  "date": "2026-10-21",
  "updated": "2026-12-30",
  "minutes": 6,
  "cat": ("Başlangıç", "Basics"),
  "related": ["mesaj-gelmiyor", "gosterilmiyor", "benzer-kitle"],
  "tr": {
    "slug": "one-cikar-mi-reklam-yoneticisi-mi",
    "title": "Öne Çıkar mı, Reklam Yöneticisi mi? Farklar ve doğru seçim",
    "desc": "Öne Çıkar ile Meta Reklam Yöneticisi farkları: hedef, kitle, test ve ölçüm. Öne çıkarılan gönderinin performansı nasıl artırılır, ne zaman kampanyaya geçilir?",
    "answer": "Öne Çıkar, mevcut bir gönderiyi birkaç dokunuşla reklama çeviren hızlı ama sınırlı bir araçtır. Meta Reklam Yöneticisi ise kampanya hedefi, kitle, yerleşim, test ve dönüşüm ölçümü üzerinde tam kontrol verir. Tek bir gönderiyi hızlıca yaymak için Öne Çıkar yeterli olabilir; düzenli mesaj, kayıt veya satış hedefliyorsanız doğru kurulmuş bir Reklam Yöneticisi kampanyası genellikle daha verimlidir.",
    "body": """
<p>“Öne Çıkar yaptığımda mesaj geliyordu, şimdi reklam veriyoruz ama kimse yazmıyor.” Bu cümleyi işletme sahiplerinden çok sık duyuyoruz. Asıl mesele butonun kendisi değil, arkasındaki [[services|reklam kurgusu]]. Bu yazıda iki aracın farkını, hangisini ne zaman seçmeniz gerektiğini ve Öne Çıkar'dan Reklam Yöneticisi'ne nasıl geçeceğinizi anlatıyoruz.</p>
<h2>Öne Çıkar nedir?</h2>
<p>Facebook sayfanızdaki ya da İnstagram profilinizdeki mevcut bir gönderiyi birkaç dokunuşla reklama çeviren hızlı bir araçtır. Gönderinin altındaki butona basar; hedefi, kitleyi, bütçeyi ve süreyi seçer, ödemeyi onaylarsınız (<a href="https://www.facebook.com/business/help/347839548598012" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi: Facebook'ta gönderi öne çıkarma</a>, <a href="https://www.facebook.com/business/help/1067656009937668" target="_blank" rel="noopener">İnstagram gönderisi öne çıkarma</a>). Kolaydır ama hedefleme, yerleşim ve ölçüm seçenekleri sınırlıdır.</p>
<h2>Öne Çıkar ile Reklam Yöneticisi arasındaki farklar nelerdir?</h2>
<table>
<thead><tr><th></th><th>Öne Çıkar</th><th>Reklam Yöneticisi</th></tr></thead>
<tbody>
<tr><td>Nereden açılır?</td><td>Gönderinin altındaki butondan</td><td>Reklam Yöneticisi panelinden</td></tr>
<tr><td>Reklam içeriği</td><td>Yalnızca mevcut bir gönderi</td><td>Mevcut gönderi veya sıfırdan reklam, birden fazla varyasyon</td></tr>
<tr><td>Kampanya hedefi</td><td>Sınırlı hedef seçenekleri</td><td>Bilinirlik, trafik, etkileşim, potansiyel müşteri, satış gibi hedefler</td></tr>
<tr><td>Kitle</td><td>Temel konum, yaş ve ilgi alanı seçimi</td><td>Özel kitle, benzer kitle, yeniden hedefleme, hariç tutma</td></tr>
<tr><td>Test</td><td>Pratikte tek reklam</td><td>Aynı kampanyada farklı görsel ve metinleri karşılaştırma</td></tr>
<tr><td>Ölçüm</td><td>Temel sonuçlar</td><td>Piksel ve dönüşüm takibiyle ayrıntılı raporlama</td></tr>
</tbody>
</table>
<p>Özetle Öne Çıkar “bu gönderiyi daha çok kişi görsün” der; Reklam Yöneticisi ise “şu sonucu, şu kitleden, şu bütçeyle getir” diye kurulur.</p>
<h2>Reklam Yöneticisi neyi farklı yapar?</h2>
<ul>
<li><strong>Doğru hedef:</strong> Mesaj, form veya satış gibi net bir sonuç için optimize edersiniz.</li>
<li><strong>Kitle kontrolü:</strong> Lokasyon ve ilgi alanının yanında [[post:benzer-kitle|benzer hedef kitle]] ve [[post:yeniden-hedefleme|yeniden hedefleme]] kullanırsınız.</li>
<li><strong>Test:</strong> Farklı görsel ve metinleri aynı anda deneyip kazananı bulursunuz.</li>
<li><strong>Ölçüm:</strong> Piksel ve dönüşüm takibiyle reklamın gerçekten ne getirdiğini görürsünüz; e-ticarette bunun için [[post:donusum-api|Meta Dönüşüm API ile pikseli birlikte kurmanızı]] öneriyoruz.</li>
</ul>
<h2>Öne Çıkar ne zaman yeterlidir?</h2>
<p>Öne Çıkar'ı tamamen kötü bir araç olarak görmüyoruz. Şu durumlarda işinizi görebilir:</p>
<ul>
<li>Zaten iyi etkileşim almış tek bir gönderiyi yerel çevrenizde daha çok kişiye göstermek istiyorsanız,</li>
<li>Bir etkinliği, açılışı ya da kısa süreli bir duyuruyu hızlıca yaymak istiyorsanız,</li>
<li>Reklam hesabınız yeni ve küçük bir bütçeyle platformu tanımak istiyorsanız.</li>
</ul>
<p>Ama düzenli mesaj, kayıt ya da satış bekliyorsanız, sonucu ölçmeden ve test etmeden bütçe artırmak çoğu zaman parayı tahmine harcamak demektir. Test bütçesini nasıl hesapladığımızı [[post:reklam-butcesi|Meta reklam bütçesi rehberimizde]] anlattık.</p>
<h2>Öne çıkarılan gönderinin performansı nasıl artırılır?</h2>
<p>Şimdilik Öne Çıkar ile devam edecekseniz, sonucu en çok etkileyen seçimler bütçeden önce gelir. Öne çıkardığımız gönderilerde şu sırayı izliyoruz:</p>
<ol>
<li><strong>Doğru gönderiyi seçin:</strong> En yeni gönderiyi değil, organik olarak zaten yorum, kaydetme ve paylaşım alan gönderiyi öne çıkarın.</li>
<li><strong>İstediğiniz sonuca uygun hedefi seçin:</strong> Mesaj istiyorsanız daha fazla etkileşim yerine mesaj hedefini, site ziyareti istiyorsanız web sitesi hedefini seçin.</li>
<li><strong>Kitleyi kendiniz belirleyin:</strong> Önerilen kitleyi olduğu gibi kabul etmek yerine konumu gerçekten hizmet verdiğiniz bölgeyle, yaşı da müşteri profilinizle sınırlayın.</li>
<li><strong>Net bir buton ekleyin:</strong> “Mesaj Gönder” ya da “Daha Fazla Bilgi Al” gibi bir buton, kullanıcıya bir sonraki adımı söyler.</li>
<li><strong>Yeterli süre tanıyın:</strong> Tek günlük yüksek bütçe yerine birkaç gün süren dengeli bir bütçe, gönderinin gerçekten işe yarayıp yaramadığını daha iyi gösterir.</li>
</ol>
<h3>Öne Çıkar'ın işe yarayıp yaramadığını hangi sonuçlar gösterir?</h3>
<p>Yalnızca erişime ve beğeniye bakmayın. Mesaj hedefliyorsanız başlatılan mesajlaşma sayısına ve mesaj başına maliyete, site ziyareti hedefliyorsanız bağlantı tıklamalarına ve tıklama oranına bakın. Gösterim çok, tıklama ya da mesaj yoksa sorun genellikle kitlede, teklifte ya da görseldedir. Aynı kişiler reklamı tekrar tekrar görüyor ama sonuç artmıyorsa kitle size dar geliyor olabilir. Bu adımlardan sonra sonuç hâlâ yerinde sayıyorsa aynı gönderiyi Reklam Yöneticisi'nde bir kampanya olarak yeniden kurma zamanı gelmiştir.</p>
<h2>Reklam Yöneticisi'ne geçince sonuçlar neden düşer?</h2>
<p>Reklam Yöneticisi güçlüdür ama yanlış kurulursa Öne Çıkar'dan bile kötü sonuç verebilir. Yanlış hedef, gereksiz geniş kitle ya da çok küçük parçalara bölünmüş bütçe en yaygın sebeplerdir. Ayrıntıları [[post:mesaj-gelmiyor|mesaj gelmeyen reklamların 5 sebebi]] yazısında anlattık.</p>
<h2>Öne Çıkar'dan Reklam Yöneticisi'ne nasıl geçilir?</h2>
<p>İyi çalışan bir gönderiyi kaybetmeden Reklam Yöneticisi'ne taşıyabilirsiniz. Meta, sayfa gönderilerinden Reklam Yöneticisi'nde reklam oluşturmayı destekliyor (<a href="https://www.facebook.com/business/help/286603491434313" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Biz şu sırayı izliyoruz:</p>
<ol>
<li><strong>Hedefi belirleyin:</strong> Mesaj mı, form mu, satış mı? Kampanya hedefini buna göre seçin.</li>
<li><strong>Mevcut gönderiyi seçin:</strong> Reklam düzeyinde yeni reklam yazmak yerine mevcut gönderiyi kullanın; böylece gönderinin beğeni ve yorumları reklamda görünmeye devam eder.</li>
<li><strong>Kitleyi daraltmadan kurun:</strong> Konumu gerçekten hizmet verdiğiniz bölgeyle sınırlayın, ilgi alanlarını üst üste yığmayın.</li>
<li><strong>Bir varyasyon ekleyin:</strong> Aynı reklam setine farklı görsel ya da açılış cümlesiyle ikinci bir reklam koyun.</li>
<li><strong>Ölçümü kontrol edin:</strong> Mesaj, form veya satış sonuçlarının raporda görüldüğünden emin olun.</li>
<li><strong>Birkaç gün bekleyin:</strong> İlk günlerde sık değişiklik yapmayın; karar vermeden önce yeterli sonuç birikmesine izin verin.</li>
</ol>
<h2>Öne Çıkar butonu neden görünmüyor?</h2>
<p>Bazı gönderilerde ya da hesap durumlarında Öne Çıkar seçeneği kullanılamayabilir; Meta olası sebepleri ayrı bir yardım sayfasında listeliyor (<a href="https://www.facebook.com/business/help/1575107409431290" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi: Öne Çıkar kullanılamıyor</a>). Buton görünüyor, reklam onaylanıyor ama yine de yayına girmiyorsa [[post:gosterilmiyor|reklamın aktif olup gösterilmemesinin 7 sebebine]] bakın.</p>
<h2>Hangisini seçmeli?</h2>
<p>Tek bir gönderiyi hızlıca daha çok kişiye göstermek istiyorsanız Öne Çıkar yeterli olabilir. Düzenli mesaj, kayıt ya da satış hedefliyorsanız Reklam Yöneticisi'ni doğru kurgulamak uzun vadede genellikle daha verimlidir. Kurulumu kendiniz yapmak isterseniz [[training|canlı eğitimde]] kendi hesabınız üzerinde birlikte kuruyoruz. Satılık ya da kiralık bir portföyü duyururken neden Reklam Yöneticisi'ni tercih ettiğimizi [[post:emlak|emlak reklamı nasıl yapılır rehberimizde]] anlattık. Salon gibi yerel hizmet işletmeleri için aynı geçişi [[post:guzellik|güzellik salonu reklamı rehberimizde]] adım adım ele aldık.</p>
""",
    "faq": [
      ("Öne Çıkar ile reklam vermek aynı şey mi?", "Hayır. Öne Çıkar da bir reklamdır ama hedefleme, test ve ölçüm seçenekleri Reklam Yöneticisi'ne göre çok sınırlıdır."),
      ("Küçük bir işletme Reklam Yöneticisi kullanmalı mı?", "Düzenli müşteri hedefliyorsa evet. Küçük bütçede bile doğru hedef ve odaklı bir kitleyle Reklam Yöneticisi genellikle daha verimli sonuç verir."),
      ("Öne çıkardığım gönderiyi Reklam Yöneticisi'nde kullanabilir miyim?", "Evet. Reklam Yöneticisi'nde reklam oluştururken mevcut gönderiyi seçebilirsiniz; böylece gönderinin beğeni ve yorumları reklamda görünmeye devam eder."),
      ("Öne Çıkar butonu neden görünmüyor?", "Bazı gönderi türlerinde, reklam politikalarına takılan içeriklerde ya da hesap kısıtlamalarında Öne Çıkar kullanılamayabilir. Meta'nın yardım sayfasında olası sebepler listeleniyor."),
      ("Öne çıkarılan gönderinin performansı nasıl artırılır?", "Organik olarak zaten iyi çalışan bir gönderiyi seçin, istediğiniz sonuca uygun hedefi (örneğin mesaj) işaretleyin, konum ve yaşı kendiniz belirleyin, net bir buton ekleyin ve karar vermeden önce gönderiye birkaç gün tanıyın."),
      ("Öne çıkarılan gönderide hangi sonuçlara bakmalıyım?", "Beğeni ve erişim yerine hedefinize uygun sonuca bakın: mesaj hedefinde başlatılan mesajlaşma ve mesaj başına maliyet, site ziyaretinde bağlantı tıklaması ve tıklama oranı."),
    ],
  },
  "en": {
    "slug": "boost-or-ads-manager",
    "title": "Facebook Boost vs Ads Manager: which gets better results?",
    "desc": "Boost post or Ads Manager? Compare objectives, targeting, testing and tracking, learn how to improve boosted ad performance and when to switch to a campaign.",
    "answer": "Boost turns an existing post into an ad in a few taps — fast but limited. Meta Ads Manager gives full control over the campaign objective, audience, placements, testing and conversion tracking. Boost can be enough to quickly spread one post; if you want steady messages, sign-ups or sales, a well-built Ads Manager campaign is usually more efficient.",
    "body": """
<p>“We got messages when we boosted posts, but now that we run ads nobody writes.” We hear this from business owners all the time. The issue isn't the button itself, it's the [[services|ad setup]] behind it. Below we compare the two tools, explain when each one makes sense and show how to move a boosted post into Ads Manager.</p>
<h2>What is Boost?</h2>
<p>A quick tool that turns an existing Facebook Page or Instagram post into an ad. You tap the button under the post, pick a goal, audience, budget and duration, and confirm payment (<a href="https://www.facebook.com/business/help/347839548598012" target="_blank" rel="noopener">Meta Business Help Center: boost a post on Facebook</a>, <a href="https://www.facebook.com/business/help/1067656009937668" target="_blank" rel="noopener">boost an Instagram post</a>). It's easy, but its targeting, placement and measurement options are limited.</p>
<h2>Boost vs Ads Manager: what are the key differences?</h2>
<table>
<thead><tr><th></th><th>Boost</th><th>Ads Manager</th></tr></thead>
<tbody>
<tr><td>Where you start</td><td>The button under a post</td><td>The Ads Manager dashboard</td></tr>
<tr><td>Creative</td><td>One existing post only</td><td>An existing post or a new ad, with several variations</td></tr>
<tr><td>Objective</td><td>A short list of goals</td><td>Awareness, traffic, engagement, leads, sales and more</td></tr>
<tr><td>Audience</td><td>Basic location, age and interests</td><td>Custom and lookalike audiences, retargeting, exclusions</td></tr>
<tr><td>Testing</td><td>In practice, a single ad</td><td>Compare images and copy within one campaign</td></tr>
<tr><td>Measurement</td><td>Basic results</td><td>Detailed reporting with the pixel and conversion tracking</td></tr>
</tbody>
</table>
<p>In short, Boost says “show this post to more people”; an Ads Manager campaign says “bring this result, from this audience, on this budget”.</p>
<h2>What does Ads Manager do differently?</h2>
<ul>
<li><strong>The right objective:</strong> optimize for a clear result like messages, leads or sales.</li>
<li><strong>Audience control:</strong> use location, interests, [[post:benzer-kitle|lookalike audiences]] and [[post:yeniden-hedefleme|retargeting]].</li>
<li><strong>Testing:</strong> try different images and copy at once and find the winner.</li>
<li><strong>Measurement:</strong> with the pixel and conversion tracking you see what the ad really brings in; for online stores we recommend pairing it with the [[post:donusum-api|Meta Conversions API]].</li>
</ul>
<h2>When is boosting a post enough?</h2>
<p>Boost isn't a bad tool. It can do the job when:</p>
<ul>
<li>you want a post that already performs well organically to reach more people nearby,</li>
<li>you're promoting an event, an opening or a short-lived announcement,</li>
<li>your ad account is new and you want to get familiar with paid reach on a small budget.</li>
</ul>
<p>If you expect steady messages, sign-ups or sales, though, raising the budget without measuring or testing usually means spending on guesswork. We show how we size a test budget in our [[post:reklam-butcesi|Meta ads budget guide]].</p>
<h2>How can you improve boosted ad performance?</h2>
<p>If you stay with Boost for now, a few choices make a real difference:</p>
<ul>
<li><strong>Boost the right post:</strong> pick one that already gets comments and saves organically, not the newest one by default.</li>
<li><strong>Choose a goal that matches what you want:</strong> if you want messages, pick the messages goal rather than more engagement.</li>
<li><strong>Set the audience yourself:</strong> limit the location to the area you serve and a sensible age range instead of accepting the suggested audience.</li>
<li><strong>Add a clear button:</strong> “Send message” or “Learn more” tells people what to do next.</li>
<li><strong>Give it enough time:</strong> a few days with a steady budget tells you more than one day with a large one.</li>
</ul>
<h3>Which numbers show whether a boost is working?</h3>
<p>Don't judge a boost by reach and likes alone. If you boosted for messages, look at messaging conversations started and cost per conversation; if you boosted for website visits, look at link clicks and click-through rate. Lots of impressions with no clicks or messages usually points to the audience, the offer or the creative. If the same people keep seeing the ad while results stay flat, the audience may be too small. If results are still flat after these fixes, it's usually time to rebuild the same post as an Ads Manager campaign.</p>
<h2>Why do results drop after switching to Ads Manager?</h2>
<p>Ads Manager is powerful, but set up wrong it can perform worse than Boost. A wrong objective, an oversized audience or budgets split too thin are the usual causes. We cover them in [[post:mesaj-gelmiyor|8 reasons your ad gets impressions but no messages]].</p>
<h2>How do you move from Boost to Ads Manager?</h2>
<p>You can take a post that works into Ads Manager without losing it — Meta supports creating ads from Page posts there (<a href="https://www.facebook.com/business/help/286603491434313" target="_blank" rel="noopener">Meta Business Help Center</a>). This is the order we follow:</p>
<ol>
<li><strong>Pick the objective:</strong> messages, leads or sales — choose the campaign objective to match.</li>
<li><strong>Use the existing post:</strong> at ad level, select the existing post instead of writing a new ad, so its likes and comments carry over.</li>
<li><strong>Keep the audience realistic:</strong> limit location to where you actually serve and don't stack interests.</li>
<li><strong>Add one variation:</strong> put a second ad with a different image or opening line in the same ad set.</li>
<li><strong>Check tracking:</strong> make sure messages, leads or purchases show up in reporting.</li>
<li><strong>Give it a few days:</strong> avoid frequent edits early on and let results build up before deciding.</li>
</ol>
<h2>Why is the Boost button missing or unavailable?</h2>
<p>Boost can be unavailable for some posts or account situations; Meta lists the possible reasons on a dedicated help page (<a href="https://www.facebook.com/business/help/1575107409431290" target="_blank" rel="noopener">Meta Business Help Center: boost unavailable</a>). If the ad is approved but still not running, see [[post:gosterilmiyor|7 reasons an active Meta ad isn't delivering]].</p>
<h2>Which one should you choose?</h2>
<p>To quickly show one post to more people, Boost may be enough. If you want steady messages, sign-ups or sales, a well-built Ads Manager setup is usually more efficient in the long run. Want to set it up yourself? In our [[training|live training]] we build it together on your own account. For property listings specifically, see our [[post:emlak|step-by-step guide to real estate Facebook ads]]. For local service businesses such as salons, see our [[post:guzellik|beauty salon Facebook ads guide]].</p>
""",
    "faq": [
      ("Is boosting a post the same as running an ad?", "No. Boost is an ad too, but its targeting, testing and measurement options are far more limited than Ads Manager."),
      ("Should a small business use Ads Manager?", "Yes, if it wants steady customers. Even on a small budget, the right objective and a focused audience usually make Ads Manager more efficient."),
      ("Can I use a boosted post in Ads Manager?", "Yes. When creating an ad in Ads Manager you can select an existing post, so its likes and comments stay visible on the ad."),
      ("Why can't I boost my post?", "Boost may be unavailable for certain post types, content that conflicts with ad policies, or restricted accounts. Meta's help page lists the possible reasons."),
      ("How do I make a boosted post perform better?", "Boost a post that already does well organically, pick the goal that matches what you want (for example messages), set the location and age yourself, add a clear button and give it a few days before judging."),
      ("Which results should I check on a boosted post?", "Check the result that matches your goal rather than likes or reach: messaging conversations and cost per conversation for message boosts, link clicks and click-through rate for website boosts."),
    ],
  },
},
{
  "key": "anaokulu",
  "date": "2026-10-14",
  "updated": "2026-12-20",
  "minutes": 8,
  "cat": ("Anaokulları", "Preschools"),
  "related": ["anaokulu-rehber", "anaokulu-google", "yeniden-hedefleme"],
  "tr": {
    "slug": "anaokulu-reklamlari-dogru-veliye-ulasmak",
    "title": "Anaokulu reklamında veli hedefleme: doğru veliye ulaşmak",
    "desc": "Anaokulu reklamında veli hedefleme nasıl yapılır? Meta'da lokasyon, yaş, kendi veli listeniz ve benzer kitlelerle doğru veliye ulaşmanın 4 kuralı.",
    "answer": "Anaokulu reklamında doğru veliye ulaşmak için hedeflemeyi okulun çevresindeki dar bir lokasyonla başlatın, yaşı kendi kayıt verinize göre seçin, “ebeveyn” ilgi alanlarına tek başına güvenmeyin. Ardından gerçek sınıf içerikleriyle güven verin, fiyat sorusuna ziyaret davetiyle cevap verin ve bütçeyi kayıt dönemine göre dağıtın.",
    "body": """
<p>Anaokulu reklamlarında yüksek görüntülenme her zaman yüksek kayıt anlamına gelmez. Bir veli, çocuğunu emanet edeceği okulu seçerken yalnızca etkinliklere veya fiyata bakmaz; önce güven arar. Reklamın bu veliye ulaşması ise doğru hedeflemeyle başlar. Anaokulları için yürüttüğümüz [[services|Meta reklam yönetiminde]] en çok aşağıdaki dört kurala dikkat ediyoruz; önce de en sık sorulan soruyu cevaplayalım: Meta'da veliler nasıl hedeflenir?</p>
<h2>Meta'da velileri nasıl hedeflersiniz?</h2>
<p>Meta'da “okul öncesi çağda çocuğu olan veli” diye kesin bir kitle seçemezsiniz. Ayrıntılı hedeflemede ebeveynlikle ilgili seçenekler zaman zaman görünse de Meta bu listeyi dönem dönem daraltıyor; örneğin hassas konularla ilgili seçenekleri 19 Ocak 2022'den itibaren kaldırdı (<a href="https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/" target="_blank" rel="noopener">Meta for Developers</a>). Bu yüzden veli kitlesini birkaç katmanın birleşimiyle kuruyoruz:</p>
<ol>
<li><strong>Lokasyon:</strong> Okul adresine iğne bırakın ve velinin her gün rahatça ulaşabileceği bir yarıçap seçin. Meta, bir noktanın çevresinde 1 ile 80 kilometre arasında yarıçap tanımlamaya izin verir (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). Veli hedeflemesinde asıl sınırı bu katman çizer.</li>
<li><strong>Yaş:</strong> Kayıtlı velilerinizin yaş aralığına bakın ve reklamı bu aralığa göre kurun. Tahmin yerine kendi verinizi kullanmak, gösterimleri gerçek velilere yaklaştırır.</li>
<li><strong>Kendi veli listeniz:</strong> Mevcut ya da önceki dönem velilerinizin iletişim bilgileriyle bir özel hedef kitle oluşturabilirsiniz; Meta bu bilgileri hash'leyerek kullanıcılarla eşleştirir (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Listeyi yalnızca KVKK kapsamında gerekli aydınlatmayı yaptığınız ve izin aldığınız kişilerle kullanın.</li>
<li><strong>Benzer hedef kitle:</strong> Veli listenizi ya da okul sayfanızla etkileşime geçenleri kaynak olarak kullanıp onlara benzeyen kişilere ulaşabilirsiniz (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Okul çevresiyle sınırlandırıldığında yeni veli bulmak için iyi bir başlangıçtır. Kaynak seçimini ve yüzde ayarını [[post:benzer-kitle|benzer hedef kitle nasıl oluşturulur]] yazımızda adım adım anlattık.</li>
<li><strong>Etkileşim ve site ziyaretçisi kitleleri:</strong> İnstagram hesabınızla, Facebook sayfanızla ya da web sitenizle etkileşime geçen veliler, okulu zaten tanıyan sıcak bir kitledir. Bu kişilere tanışma ziyareti veya açık kapı daveti gösterebilirsiniz; kurulumunu [[post:yeniden-hedefleme|Meta'da yeniden hedefleme rehberimizde]] anlattık. Site ziyaretçilerini doğru yakalamak için ölçüm altyapısını [[post:donusum-api|Meta Pikseli ve Dönüşüm API]] ile kurmanız gerekir.</li>
</ol>
<p>Son bir not: Advantage+ kitle açıkken Meta, daha iyi sonuç öngördüğünde yaş önerilerinizin dışına çıkabilir (<a href="https://www.facebook.com/business/help/273363992030035" target="_blank" rel="noopener">Meta İşletme Yardım Merkezi</a>). Bu kötü bir şey değildir; ama lokasyonu dar tutmak, bütçenin şehrin öbür ucuna gitmesini önler.</p>
<table>
<thead><tr><th>Hedefleme katmanı</th><th>Ne işe yarar?</th><th>Dikkat edilecek nokta</th></tr></thead>
<tbody>
<tr><td>Lokasyon yarıçapı</td><td>Okula ulaşabilecek velileri ayırır</td><td>Şehir geneli seçmeyin</td></tr>
<tr><td>Yaş aralığı</td><td>Veli olma ihtimali yüksek yaşları seçer</td><td>Kendi kayıt verinize dayandırın</td></tr>
<tr><td>Veli listesi (özel hedef kitle)</td><td>Tanıdığınız velilere yeniden ulaşır</td><td>KVKK izni ve aydınlatma şart</td></tr>
<tr><td>Benzer hedef kitle</td><td>Velilerinize benzeyen yeni kişileri bulur</td><td>Lokasyonla birlikte kullanın</td></tr>
<tr><td>Etkileşim kitlesi</td><td>Okulu tanıyanlara ziyaret daveti gösterir</td><td>Kitle küçükse sık gösterime dikkat</td></tr>
</tbody>
</table>
<h2>Reklam Yöneticisi'nde veli hedeflemesi adım adım nasıl kurulur?</h2>
<p>Yukarıdaki katmanları Meta Reklam Yöneticisi'nde şu sırayla kuruyoruz:</p>
<ol>
<li><strong>Kampanya amacını seçin:</strong> Velilerden WhatsApp ya da Messenger mesajı bekliyorsanız etkileşim, form bekliyorsanız potansiyel müşteri amacı uygundur. Bilinirlik dönemi için erişim amacı kullanılabilir.</li>
<li><strong>Lokasyonu girin:</strong> Reklam seti düzeyinde okul adresine iğne bırakıp yarıçapı belirleyin. Meta'nın Advantage+ kitle dokümanına göre lokasyon, minimum yaş, dil ve özel hedef kitle hariç tutmaları “pazarlığa kapalı” sınırlardır; Advantage+ kitle açıkken bile bu sınırların dışına çıkılmaz (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Minimum yaşı belirleyin:</strong> Aynı dokümana göre Advantage+ kitle açıkken minimum yaşı 18 ile 25 arasında seçebilirsiniz, üst yaş ise 65 olarak sabit kalır. Daha dar bir yaş aralığı istiyorsanız bunu öneri olarak girin; Meta bunu bir yön sinyali olarak kullanır.</li>
<li><strong>Kitle önerilerini ekleyin:</strong> Veli listenizden oluşturduğunuz özel hedef kitleyi ve benzer hedef kitleyi öneri olarak ekleyin.</li>
<li><strong>Mevcut velileri hariç tutun:</strong> Kayıt reklamında zaten kayıtlı velileri hariç tutmak, bütçeyi yeni ailelere ayırır.</li>
<li><strong>Eski reklam setlerini kontrol edin:</strong> Meta, bazı ayrıntılı hedefleme seçeneklerini birleştirdi ve kaldırılan seçenekleri kullanan reklam setlerinin 15 Ocak 2026'dan itibaren yayını durdurduğunu duyurdu (<a href="https://www.socialmediatoday.com/news/meta-removes-more-detailed-ad-targeting-options-facebook-instagram/757856/" target="_blank" rel="noopener">Social Media Today</a>). Geçen dönemden kopyaladığınız bir reklam seti yayın almıyorsa önce hedeflemesine bakın; diğer sebepler için [[post:gosterilmiyor|reklam aktif ama gösterilmiyor rehberimize]] göz atın.</li>
</ol>
<h2>Google Ads'te veliler nasıl hedeflenir?</h2>
<p>Google Ads'te Meta'dan farklı olarak “ebeveyn durumu” (Ebeveyn, Ebeveyn değil, Bilinmiyor) adlı bir demografik hedefleme seçeneği vardır. Google Ads Yardım sayfasına göre bu seçenek Görüntülü Reklam Ağı, Video ve Demand Gen kampanyalarında listelenir; Arama kampanyalarında listelenen demografik seçenekler ise yaş, cinsiyet ve hane geliridir (<a href="https://support.google.com/google-ads/answer/2580383" target="_blank" rel="noopener">Google Ads Yardım</a>). Yani “yakınımdaki anaokulu” diye arama yapan veliyi ebeveyn durumuyla değil, anahtar kelime ve lokasyonla yakalarsınız. Arama kampanyasının kurulumunu [[post:anaokulu-google|anaokulu Google Ads rehberimizde]] adım adım anlattık.</p>
<p>Hedefleme doğru kurulsa bile reklamın kayıt getirmesi için aşağıdaki dört kural belirleyicidir.</p>
<h2>1. Lokasyonu neden daraltmalısınız?</h2>
<p>Veliler çoğunlukla evlerine ya da iş yerlerine yakın okul tercih eder. Okulunuzun çevresinde makul bir yarıçap seçin; şehrin öbür ucundaki gösterimler bütçenizi boşa harcar. Bu, [[post:mesaj-gelmiyor|mesaj gelmeyen reklamların]] en yaygın sebeplerinden biridir. Servis güzergâhınız varsa yarıçapı ona göre genişletin.</p>
<h2>2. Güveni nasıl öne çıkarırsınız?</h2>
<p>Gerçek sınıf fotoğrafları, öğretmen tanıtımları, güvenlik önlemleri ve veli yorumları stok görsellerden çok daha fazla mesaj getirir. Veli, okulun içini görmek ister. Çocukların yüzünün göründüğü her içerik için velilerden yazılı izin alın.</p>
<h2>3. “Fiyatınız nedir?” sorusuna nasıl cevap vermeli?</h2>
<p>Fiyat soran veli bir daha yazmıyorsa sorun her zaman fiyatın yüksekliği değildir. Cevabınızda okulunuzun farkını, bir ziyaret davetini ve net bir sonraki adımı verin. Sadece rakam yazmak konuşmayı bitirir.</p>
<h2>4. Bütçeyi ne zaman harcamalı?</h2>
<p>Kayıt döneminden önce bilinirliği artırın, kayıt döneminde mesaj ve form kampanyalarına ağırlık verin. Tüm bütçeyi son haftaya bırakmak hem pahalıdır hem de güven oluşturmaya zaman bırakmaz. Bunun için “Öne Çıkar” yerine [[post:one-cikar|Reklam Yöneticisi]] kullanmak gerekir.</p>
<h2>Sonuç</h2>
<p>Doğru veli hedeflemesi, güven veren içerik ve iyi yönetilen mesaj akışı bir araya geldiğinde reklam bütçeniz görüntülenme değil kayıt getirmeye başlar. Kurulumu adım adım görmek isterseniz [[post:anaokulu-rehber|anaokulu reklamı nasıl yapılır rehberimize]] bakabilir, okulunuz için [[contact|ücretsiz ön görüşme]] talep edebilirsiniz.</p>
""",
    "faq": [
      ("Meta'da sadece velileri hedeflemek mümkün mü?", "Kesin bir “veli” kitlesi seçilemez. Okul çevresiyle sınırlı lokasyon, kayıt verinize dayalı yaş aralığı, kendi veli listenizden özel hedef kitle ve benzer hedef kitle birlikte kullanıldığında gösterimler büyük ölçüde velilere yönelir."),
      ("Anaokulu reklamı için lokasyon yarıçapı ne kadar olmalı?", "Okulun bulunduğu semte ve ulaşıma göre değişir; genelde velilerin günlük olarak ulaşabileceği birkaç kilometrelik bir alan yeterlidir. Meta 1 ile 80 kilometre arasında yarıçap tanımlamaya izin verir."),
      ("Veli telefon listemi reklamda kullanabilir miyim?", "Meta'da müşteri listesiyle özel hedef kitle oluşturulabilir; ancak listeyi yalnızca KVKK kapsamında aydınlatma yaptığınız ve izin aldığınız kişilerle kullanmalısınız."),
      ("Advantage+ kitle açıkken veli hedeflemem bozulur mu?", "Lokasyon, minimum yaş, dil ve hariç tutulan özel hedef kitleler Advantage+ kitle açıkken de sınır olarak korunur. Yaş aralığı ve ilgi alanları gibi diğer seçimler ise öneri gibi çalışır; bu yüzden veli hedeflemesinin asıl sınırını dar bir lokasyonla çizin."),
      ("Google Ads'te velileri hedefleyebilir miyim?", "Evet, Google Ads'te ebeveyn durumu demografik seçeneği vardır; Görüntülü Reklam Ağı, Video ve Demand Gen kampanyalarında listelenir. Arama kampanyalarında ise velileri anahtar kelime ve lokasyonla yakalarsınız."),
      ("Anaokulu reklamlarında hangi içerik daha çok mesaj getirir?", "Gerçek sınıf fotoğrafları, öğretmen tanıtımları, güvenlik önlemleri ve veli yorumları stok görsellerden daha fazla güven ve mesaj getirir."),
    ],
  },
  "en": {
    "slug": "preschool-ads-reaching-the-right-parents",
    "title": "How to target parents with Facebook ads: preschool guide",
    "desc": "How to target parents with Meta ads for preschool enrollment: location, age, your own parent list and lookalikes, plus 4 rules that turn ad views into enrollments.",
    "answer": "Meta has no exact “parents of preschoolers” audience, so build one in layers: a tight radius around your school, an age range based on your own enrollment data, a customer list of parents who agreed to it, and lookalikes of that list. Then earn trust with real classroom content, answer price questions with a visit invitation and time your budget around enrollment.",
    "body": """
<p>In preschool advertising, high views don't always mean high enrollment. When choosing a school for their child, parents don't just look at activities or price; first they look for trust. Reaching those parents starts with targeting. In our [[services|Meta ads management]] for preschools, these are the four rules we focus on most, but first, the question we hear most: how do you actually target parents with ads on Meta?</p>
<h2>How do you target parents with Meta ads?</h2>
<p>You can't select an exact “parents of preschool-age children” audience on Meta. Parent-related detailed targeting options appear at times, but Meta trims that list periodically, for example removing options tied to sensitive topics from January 19, 2022 (<a href="https://developers.facebook.com/blog/post/2021/12/08/updating-metas-detailed-targeting-options/" target="_blank" rel="noopener">Meta for Developers</a>). So we build the parent audience from several layers:</p>
<ol>
<li><strong>Location:</strong> Drop a pin on your school and choose a radius parents can travel daily. Meta allows a radius of 1 to 80 km (0.63 to 50 miles) around a point (<a href="https://developers.facebook.com/docs/marketing-api/audiences/reference/basic-targeting" target="_blank" rel="noopener">Meta for Developers</a>). This is the layer that does the real limiting.</li>
<li><strong>Age:</strong> Look at the age range of your enrolled parents and set the ad to match. Your own data beats guesswork.</li>
<li><strong>Your own parent list:</strong> You can create a custom audience from the contact details of current or past parents; Meta hashes the data and matches it to people on its platforms (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/guides/custom-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Only use contacts who have agreed to it under your local privacy law.</li>
<li><strong>Lookalike audiences:</strong> Use that list, or people who engaged with your school's profile, as a source to reach people similar to them (<a href="https://developers.facebook.com/docs/marketing-api/audiences/guides/lookalike-audiences" target="_blank" rel="noopener">Meta for Developers</a>). Combined with your radius, it's a solid way to find new families. We explain source and percentage choices in our guide on [[post:benzer-kitle|how to create a lookalike audience]].</li>
<li><strong>Engagement and website audiences:</strong> Parents who engaged with your Instagram, Facebook Page or website already know your school. Show them a tour or open-house invitation; our [[post:yeniden-hedefleme|Facebook retargeting guide]] covers the setup. Capturing website visitors reliably needs tracking set up with the [[post:donusum-api|Meta Pixel and Conversions API]].</li>
</ol>
<p>One caveat: with Advantage+ audience on, Meta may go beyond your age suggestions when it expects better results (<a href="https://www.facebook.com/business/help/273363992030035" target="_blank" rel="noopener">Meta Business Help Center</a>). That's fine, but keeping the location tight stops budget leaking across the city.</p>
<table>
<thead><tr><th>Targeting layer</th><th>What it does</th><th>Watch out for</th></tr></thead>
<tbody>
<tr><td>Location radius</td><td>Keeps ads to families who can reach you</td><td>Don't pick the whole city</td></tr>
<tr><td>Age range</td><td>Focuses on likely parent ages</td><td>Base it on your enrollment data</td></tr>
<tr><td>Parent list (custom audience)</td><td>Re-reaches families you know</td><td>Consent and privacy notice required</td></tr>
<tr><td>Lookalike audience</td><td>Finds people similar to your parents</td><td>Pair it with your radius</td></tr>
<tr><td>Engagement audience</td><td>Invites people who already know you</td><td>Small audiences see ads too often</td></tr>
</tbody>
</table>
<h2>How do you set up parent targeting in Ads Manager, step by step?</h2>
<p>Here's the order we use when targeting parents and families in Meta Ads Manager:</p>
<ol>
<li><strong>Pick the objective:</strong> If you want parents to message you on WhatsApp or Messenger, use Engagement; if you want form fills, use Leads. Awareness or Reach works for the pre-season phase.</li>
<li><strong>Set the location:</strong> At ad set level, drop a pin on your school and set the radius. Meta's Advantage+ audience documentation lists location, minimum age, language and custom audience exclusions as non-negotiable constraints that are not expanded, even with Advantage+ audience on (<a href="https://developers.facebook.com/documentation/ads-commerce/marketing-api/audiences/reference/targeting-expansion/advantage-audience" target="_blank" rel="noopener">Meta for Developers</a>).</li>
<li><strong>Set the minimum age:</strong> Per the same documentation, with Advantage+ audience on you can set a minimum age between 18 and 25, while the maximum age is fixed at 65. Enter a narrower parent age range as a suggestion; Meta uses it as a signal.</li>
<li><strong>Add audience suggestions:</strong> Add the custom audience built from your parent list and its lookalike as suggestions.</li>
<li><strong>Exclude current families:</strong> For enrollment ads, excluding parents who are already enrolled keeps the budget on new families.</li>
<li><strong>Check old ad sets:</strong> Meta consolidated some detailed targeting options, and ad sets using the removed options stopped delivering from January 15, 2026 (<a href="https://www.socialmediatoday.com/news/meta-removes-more-detailed-ad-targeting-options-facebook-instagram/757856/" target="_blank" rel="noopener">Social Media Today</a>). If an ad set duplicated from last season isn't delivering, check its targeting first; for other causes, see our guide on [[post:gosterilmiyor|Facebook ads that are active but not delivering]].</li>
</ol>
<h2>How do you target parents on Google Ads?</h2>
<p>Unlike Meta, Google Ads has a “parental status” demographic (Parent, Not a parent, Unknown). Google Ads Help lists it for Display, Video and Demand Gen campaigns, while the demographics listed for Search campaigns are age, gender and household income (<a href="https://support.google.com/google-ads/answer/2580383" target="_blank" rel="noopener">Google Ads Help</a>). So a parent searching “preschool near me” is reached through keywords and location, not parental status. We cover the Search setup in our guide to [[post:anaokulu-google|Google Ads for preschools]].</p>
<p>Even with targeting right, these four rules decide whether ads bring enrollments.</p>
<h2>1. Why narrow the location?</h2>
<p>Parents mostly prefer schools close to home or work. Pick a sensible radius around your school; impressions on the other side of the city waste your budget. It's one of the most common reasons [[post:mesaj-gelmiyor|ads get no messages]]. If you run a bus route, widen the radius to match it.</p>
<h2>2. How do you put trust first?</h2>
<p>Real classroom photos, teacher introductions, safety measures and parent reviews bring far more messages than stock images. Parents want to see inside the school. Get written consent from parents for any content showing children's faces.</p>
<h2>3. How should you answer “What's your price?”</h2>
<p>If a parent who asked about price never writes back, the price isn't always too high. In your reply, give your school's difference, an invitation to visit and a clear next step. Just sending a number ends the conversation.</p>
<h2>4. When should you spend the budget?</h2>
<p>Build awareness before enrollment season, then focus on message and lead campaigns during it. Leaving the whole budget for the last week is expensive and leaves no time to build trust. This requires [[post:one-cikar|Ads Manager]] rather than Boost.</p>
<h2>The result</h2>
<p>When smart parent targeting, trust-building content and a well-managed message flow come together, your budget starts bringing enrollments instead of just views. For the hands-on setup, see our step-by-step guide on [[post:anaokulu-rehber|how to advertise to parents]], or request a [[contact|free consultation]] for your school.</p>
""",
    "faq": [
      ("Can you target only parents with Meta ads?", "There's no exact “parents” audience. A tight radius around your school, an age range from your enrollment data, a custom audience from your parent list and lookalikes of it together point most impressions at parents."),
      ("What location radius should a preschool ad use?", "It depends on the neighborhood and transport, but generally a few kilometers that parents can reach daily is enough. Meta allows 1 to 80 km (0.63 to 50 miles)."),
      ("Can I upload my parent phone list for ads?", "Meta lets you build a custom audience from a customer list, but only use contacts who agreed to it under your privacy law and were given a privacy notice."),
      ("Does Advantage+ audience break my parent targeting?", "Location, minimum age, language and custom audience exclusions stay as hard limits with Advantage+ audience on. Other choices like the age range and interests work more like suggestions, so let a tight location radius do the real limiting."),
      ("Can you target parents on Google Ads?", "Yes. Google Ads has a parental status demographic, listed for Display, Video and Demand Gen campaigns. On Search, you reach parents through keywords and location instead."),
      ("What content brings the most messages in preschool ads?", "Real classroom photos, teacher introductions, safety measures and parent reviews build more trust and bring more messages than stock images."),
    ],
  },
},
]
