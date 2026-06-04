from django.shortcuts import render
from django.utils.translation import gettext_lazy as _

TOOLS = {
    # ── Design ──────────────────────────────────────────────────────────────
    'figma': {
        'name': 'FIGMA',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/figma.png',
        'bg_color': '#f24e1e',
        'description': _(
            'Figma is a collaborative web-based interface design tool. '
            'It enables real-time co-editing, prototyping, and design-system management '
            'for teams of all sizes — from solo creators to large enterprises.'
        ),
        'description_tr': (
            'Figma, ekiplerin gerçek zamanlı olarak birlikte çalışmasına olanak tanıyan '
            'web tabanlı bir arayüz tasarım aracıdır. Prototip oluşturma, tasarım sistemi '
            'yönetimi ve birden fazla cihazda görsel oluşturma imkânı sunar.'
        ),
        'tutorial_link': 'https://help.figma.com',
        'tool_link': 'https://www.figma.com',
    },
    'adobefirefly': {
        'name': 'ADOBE FIREFLY',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/adobefirefly.png',
        'bg_color': '#ff0000',
        'description': _(
            'Adobe Firefly is a family of creative generative AI models '
            'integrated into Adobe applications. It generates images, text effects, '
            'and design variations from simple text prompts.'
        ),
        'description_tr': (
            'Adobe Firefly, Adobe uygulamalarına entegre edilmiş üretken yapay zeka '
            'modellerinden oluşan bir ailedir. Basit metin komutlarıyla resimler, '
            'metin efektleri ve tasarım varyasyonları oluşturur.'
        ),
        'tutorial_link': 'https://helpx.adobe.com/support/firefly.html',
        'tool_link': 'https://www.adobe.com/products/firefly.html',
    },
    'uizard': {
        'name': 'UIZARD',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/uizard.png',
        'bg_color': '#7b61ff',
        'description': _(
            'Uizard is an AI-powered UI design tool that converts hand-drawn sketches '
            'and screenshots into editable digital prototypes in seconds.'
        ),
        'description_tr': (
            'Uizard, el ile çizilmiş eskizleri ve ekran görüntülerini saniyeler içinde '
            'düzenlenebilir dijital prototiplere dönüştüren yapay zeka destekli bir '
            'UI tasarım aracıdır.'
        ),
        'tutorial_link': 'https://uizard.io/blog/category/tutorials',
        'tool_link': 'https://uizard.io',
    },
    'galileo': {
        'name': 'GALILEO AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/galileo.png',
        'bg_color': '#0f0f0f',
        'description': _(
            'Galileo AI generates high-quality UI designs from text descriptions, '
            'letting designers iterate on layouts and components without starting from scratch.'
        ),
        'description_tr': (
            'Galileo AI, metin açıklamalarından yüksek kaliteli kullanıcı arayüzü tasarımları '
            'oluşturur. Tasarımcıların sıfırdan başlamadan düzenler ve bileşenler üzerinde '
            'hızlı iterasyon yapmasını sağlar.'
        ),
        'tutorial_link': 'https://www.usegalileo.ai/blog',
        'tool_link': 'https://www.usegalileo.ai',
    },

    # ── Content ─────────────────────────────────────────────────────────────
    'copilot': {
        'name': 'MICROSOFT COPILOT',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/copilot.png',
        'bg_color': '#0078d4',
        'description': _(
            'Microsoft Copilot is an AI assistant embedded across Microsoft 365 apps. '
            'It drafts documents, summarises emails, creates presentations, and '
            'automates repetitive tasks using natural language commands.'
        ),
        'description_tr': (
            'Microsoft Copilot, Microsoft 365 uygulamalarına entegre edilmiş bir yapay '
            'zeka asistanıdır. Doğal dil komutlarıyla belge taslakları oluşturur, '
            'e-postaları özetler, sunumlar hazırlar ve tekrarlayan görevleri otomatikleştirir.'
        ),
        'tutorial_link': 'https://learn.microsoft.com/copilot/',
        'tool_link': 'https://copilot.microsoft.com',
    },
    'jasper': {
        'name': 'JASPER AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/jasper.png',
        'bg_color': '#ff6b35',
        'description': _(
            'Jasper AI is a marketing-focused writing assistant that generates '
            'blog posts, ad copy, social media content, and product descriptions '
            'in your brand voice at scale.'
        ),
        'description_tr': (
            'Jasper AI, pazarlama odaklı bir yazma asistanıdır. Marka sesinizde '
            'blog yazıları, reklam metinleri, sosyal medya içerikleri ve ürün '
            'açıklamaları oluşturur.'
        ),
        'tutorial_link': 'https://jasper.ai/academy',
        'tool_link': 'https://www.jasper.ai',
    },
    'copyai': {
        'name': 'COPY.AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/copyai.png',
        'bg_color': '#6c5ce7',
        'description': _(
            'Copy.ai automates the creation of marketing copy, from social posts '
            'and email campaigns to long-form blog articles, using AI trained on '
            'high-performing content.'
        ),
        'description_tr': (
            'Copy.ai, yüksek performanslı içerikler üzerinde eğitilmiş yapay zeka '
            'kullanarak sosyal medya paylaşımları, e-posta kampanyaları ve uzun formlu '
            'blog makaleleri dahil pazarlama metinlerinin oluşturulmasını otomatikleştirir.'
        ),
        'tutorial_link': 'https://support.copy.ai',
        'tool_link': 'https://www.copy.ai',
    },
    'writesonic': {
        'name': 'WRITESONIC',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/writesonic.png',
        'bg_color': '#fd7c6e',
        'description': _(
            'Writesonic is an AI writing platform for generating SEO-optimised articles, '
            'landing pages, ads, and chatbots — with built-in fact-checking and '
            'brand-voice customisation.'
        ),
        'description_tr': (
            'Writesonic, SEO uyumlu makaleler, açılış sayfaları, reklamlar ve sohbet '
            'botları oluşturmak için kullanılan bir yapay zeka yazma platformudur. '
            'Yerleşik gerçek denetimi ve marka sesi özelleştirmesi sunar.'
        ),
        'tutorial_link': 'https://docs.writesonic.com',
        'tool_link': 'https://writesonic.com',
    },

    # ── Visual ───────────────────────────────────────────────────────────────
    'dall-e': {
        'name': 'DALL-E',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/dall-e.png',
        'bg_color': '#fff3c4',
        'description': _(
            'DALL-E is an OpenAI model that generates realistic images and art from '
            'natural language descriptions. The latest version supports editing, '
            'inpainting, and variations of existing images.'
        ),
        'description_tr': (
            'DALL-E, doğal dil açıklamalarından gerçekçi görüntüler ve sanat eserleri '
            'üreten bir OpenAI modelidir. En son sürüm, mevcut görüntülerin düzenlenmesini, '
            'boyama işlemlerini ve varyasyonlarını destekler.'
        ),
        'tutorial_link': 'https://help.openai.com/en/collections/3661119-dall-e',
        'tool_link': 'https://openai.com/dall-e',
    },
    'midjourney': {
        'name': 'MIDJOURNEY',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/midjourney.png',
        'bg_color': '#1a1a2e',
        'description': _(
            'Midjourney is an AI art generator that produces highly stylised, '
            'photorealistic, and painterly images from text prompts, '
            'accessible via a Discord bot or web interface.'
        ),
        'description_tr': (
            'Midjourney, metin istemlerinden son derece stilize edilmiş, fotogerçekçi '
            've empresyonist görüntüler üreten bir yapay zeka sanat üreticisidir. '
            'Discord botu veya web arayüzü aracılığıyla erişilebilir.'
        ),
        'tutorial_link': 'https://docs.midjourney.com',
        'tool_link': 'https://www.midjourney.com',
    },
    'canva': {
        'name': 'CANVA',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/canva.png',
        'bg_color': '#00c4cc',
        'description': _(
            'Canva is an online graphic design platform with AI-powered features '
            'for creating social media graphics, presentations, posters, '
            'and other visual content without design experience.'
        ),
        'description_tr': (
            'Canva, tasarım deneyimi gerektirmeden sosyal medya grafikleri, sunumlar, '
            'posterler ve diğer görsel içerikleri oluşturmak için yapay zeka destekli '
            'özellikler sunan çevrimiçi bir grafik tasarım platformudur.'
        ),
        'tutorial_link': 'https://www.canva.com/designschool',
        'tool_link': 'https://www.canva.com',
    },
    'leonardo': {
        'name': 'LEONARDO AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/leonardo.png',
        'bg_color': '#1e1e2e',
        'description': _(
            'Leonardo AI is a creative image generation platform trained on '
            'game assets and artistic styles, offering fine-tuned models, '
            'real-time canvas editing, and 3D texture generation.'
        ),
        'description_tr': (
            'Leonardo AI, oyun varlıkları ve sanatsal stiller üzerinde eğitilmiş '
            'bir yaratıcı görüntü üretim platformudur. İnce ayarlı modeller, '
            'gerçek zamanlı tuval düzenleme ve 3D doku oluşturma sunar.'
        ),
        'tutorial_link': 'https://leonardo.ai/learn',
        'tool_link': 'https://leonardo.ai',
    },
    'napkin': {
        'name': 'NAPKIN AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/napkin.png',
        'bg_color': '#ff9f43',
        'description': _(
            'Napkin AI transforms text content into visual diagrams, infographics, '
            'and flowcharts automatically, making complex information '
            'easy to understand and share.'
        ),
        'description_tr': (
            'Napkin AI, metin içeriğini otomatik olarak görsel diyagramlara, '
            'infografiklere ve akış şemalarına dönüştürür. Karmaşık bilgilerin '
            'anlaşılmasını ve paylaşılmasını kolaylaştırır.'
        ),
        'tutorial_link': 'https://intercom.help/napkin-ai/en/',
        'tool_link': 'https://www.napkin.ai',
    },

    # ── Code ─────────────────────────────────────────────────────────────────
    'github': {
        'name': 'GITHUB COPILOT',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/github.png',
        'bg_color': '#24292e',
        'description': _(
            'GitHub Copilot is an AI pair programmer that suggests code completions, '
            'entire functions, and documentation in real time inside your editor, '
            'trained on billions of lines of public code.'
        ),
        'description_tr': (
            'GitHub Copilot, editörünüzde gerçek zamanlı olarak kod tamamlamaları, '
            'tam fonksiyonlar ve belgeler öneren bir yapay zeka programlama asistanıdır. '
            'Milyarlarca satır açık kaynak kodu üzerinde eğitilmiştir.'
        ),
        'tutorial_link': 'https://docs.github.com/copilot',
        'tool_link': 'https://github.com/features/copilot',
    },
    'replitai': {
        'name': 'REPLIT GHOSTWRITER',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/replitai.png',
        'bg_color': '#f26207',
        'description': _(
            'Replit Ghostwriter is an AI coding assistant integrated into the '
            'Replit cloud IDE, offering code completion, explanation, transformation, '
            'and debugging across 50+ programming languages.'
        ),
        'description_tr': (
            'Replit Ghostwriter, Replit bulut IDE\'sine entegre edilmiş bir yapay '
            'zeka kodlama asistanıdır. 50\'den fazla programlama dilinde kod '
            'tamamlama, açıklama, dönüştürme ve hata ayıklama sunar.'
        ),
        'tutorial_link': 'https://docs.replit.com/replit-ai',
        'tool_link': 'https://replit.com',
    },
    'cursor': {
        'name': 'CURSOR',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/cursor.png',
        'bg_color': '#0f0f0f',
        'description': _(
            'Cursor is an AI-first code editor built on VS Code that enables '
            'natural-language code generation, multi-file editing, and codebase-wide '
            'chat to understand and modify large projects.'
        ),
        'description_tr': (
            'Cursor, VS Code üzerine inşa edilmiş yapay zeka odaklı bir kod editörüdür. '
            'Doğal dil ile kod oluşturma, çoklu dosya düzenleme ve büyük projeleri '
            'anlamak ve değiştirmek için kod tabanı genelinde sohbet imkânı sunar.'
        ),
        'tutorial_link': 'https://docs.cursor.com',
        'tool_link': 'https://cursor.com',
    },
    'codeium': {
        'name': 'CODEIUM',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/codeium.png',
        'bg_color': '#09b894',
        'description': _(
            'Codeium is a free AI code acceleration toolkit offering autocomplete, '
            'search, and chat features across 70+ languages and 40+ editors, '
            'designed for individual developers and enterprise teams alike.'
        ),
        'description_tr': (
            'Codeium, 70\'den fazla dil ve 40\'tan fazla editörde otomatik tamamlama, '
            'arama ve sohbet özellikleri sunan ücretsiz bir yapay zeka kod hızlandırma '
            'araç setidir. Hem bireysel geliştiricilere hem de kurumsal ekiplere yöneliktir.'
        ),
        'tutorial_link': 'https://docs.codeium.com',
        'tool_link': 'https://codeium.com',
    },
    'tabnine': {
        'name': 'TABNINE',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/tabnine.png',
        'bg_color': '#6e40c9',
        'description': _(
            'Tabnine is an AI code completion assistant that runs locally or in the cloud, '
            'learning from your codebase to provide personalised suggestions '
            'while keeping your code private.'
        ),
        'description_tr': (
            'Tabnine, yerel veya bulutta çalışan bir yapay zeka kod tamamlama asistanıdır. '
            'Kodunuzu özel tutarken kişiselleştirilmiş öneriler sunmak için '
            'kod tabanınızdan öğrenir.'
        ),
        'tutorial_link': 'https://docs.tabnine.com',
        'tool_link': 'https://www.tabnine.com',
    },

    # ── Automation ───────────────────────────────────────────────────────────
    'activepieces': {
        'name': 'ACTIVEPIECES',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/activepieces.png',
        'bg_color': '#6e40c9',
        'description': _(
            'Activepieces is an open-source business automation tool that connects '
            'apps and services through a visual flow builder, enabling teams '
            'to automate repetitive tasks without writing code.'
        ),
        'description_tr': (
            'Activepieces, görsel bir akış oluşturucu aracılığıyla uygulama ve '
            'hizmetleri birbirine bağlayan açık kaynaklı bir iş otomasyonu aracıdır. '
            'Ekiplerin kod yazmadan tekrarlayan görevleri otomatikleştirmesini sağlar.'
        ),
        'tutorial_link': 'https://www.activepieces.com/docs',
        'tool_link': 'https://www.activepieces.com',
    },
    'pipedream': {
        'name': 'PIPEDREAM',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/pipedream.png',
        'bg_color': '#1c8ef9',
        'description': _(
            'Pipedream is a low-code integration and automation platform for developers '
            'that connects APIs, triggers workflows on events, and processes data '
            'with serverless Node.js, Python, or Go code.'
        ),
        'description_tr': (
            'Pipedream, geliştiriciler için API\'leri birbirine bağlayan, olaylar üzerinde '
            'iş akışlarını tetikleyen ve sunucusuz Node.js, Python veya Go kodu ile '
            'veri işleyen düşük kodlu bir entegrasyon ve otomasyon platformudur.'
        ),
        'tutorial_link': 'https://pipedream.com/docs',
        'tool_link': 'https://pipedream.com',
    },
    'tines': {
        'name': 'TINES',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/tines.png',
        'bg_color': '#00b4d8',
        'description': _(
            'Tines is a no-code automation platform designed for security and '
            'operations teams, allowing them to build sophisticated workflows '
            'that integrate with any tool using a drag-and-drop interface.'
        ),
        'description_tr': (
            'Tines, güvenlik ve operasyon ekipleri için tasarlanmış kodsuz bir otomasyon '
            'platformudur. Sürükle-bırak arayüzü kullanarak herhangi bir araçla entegre '
            'olan gelişmiş iş akışları oluşturmalarını sağlar.'
        ),
        'tutorial_link': 'https://www.tines.com/library/',
        'tool_link': 'https://www.tines.com',
    },
    'uipath': {
        'name': 'UIPATH AUTOPILOT',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/uipath.png',
        'bg_color': '#fa4616',
        'description': _(
            'UiPath is an enterprise robotic process automation (RPA) platform that '
            'automates repetitive digital tasks by recording user actions and '
            'replicating them across applications.'
        ),
        'description_tr': (
            'UiPath, kullanıcı eylemlerini kaydederek ve bunları uygulamalar genelinde '
            'kopyalayarak tekrarlayan dijital görevleri otomatikleştiren kurumsal bir '
            'robotik süreç otomasyonu (RPA) platformudur.'
        ),
        'tutorial_link': 'https://docs.uipath.com',
        'tool_link': 'https://www.uipath.com',
    },

    # ── Marketing ────────────────────────────────────────────────────────────
    'hubspot': {
        'name': 'HUBSPOT AI',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/hubspot.png',
        'bg_color': '#ff7a59',
        'description': _(
            'HubSpot AI integrates artificial intelligence across its CRM, marketing, '
            'sales, and service hubs to automate content creation, lead scoring, '
            'chatbots, and predictive analytics.'
        ),
        'description_tr': (
            'HubSpot AI, içerik oluşturmayı, müşteri adayı puanlamayı, sohbet botlarını '
            've tahmine dayalı analizleri otomatikleştirmek için yapay zekayı CRM, '
            'pazarlama, satış ve hizmet merkezlerine entegre eder.'
        ),
        'tutorial_link': 'https://academy.hubspot.com',
        'tool_link': 'https://www.hubspot.com',
    },
    'heygen': {
        'name': 'HEYGEN',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/heygen.png',
        'bg_color': '#7c3aed',
        'description': _(
            'HeyGen is an AI video generation platform that creates studio-quality '
            'videos with talking AI avatars from text scripts, '
            'supporting 40+ languages and custom avatar creation.'
        ),
        'description_tr': (
            'HeyGen, metin komut dosyalarından konuşan yapay zeka avatarlarıyla '
            'stüdyo kalitesinde videolar oluşturan bir yapay zeka video üretim '
            'platformudur. 40\'tan fazla dili ve özel avatar oluşturmayı destekler.'
        ),
        'tutorial_link': 'https://help.heygen.com',
        'tool_link': 'https://www.heygen.com',
    },
    'synthesia': {
        'name': 'SYNTHESIA',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/synthesia.png',
        'bg_color': '#5b4be1',
        'description': _(
            'Synthesia is an AI video creation platform for generating professional '
            'training and marketing videos with AI presenters from plain text, '
            'without cameras, actors, or studios.'
        ),
        'description_tr': (
            'Synthesia, kamera, oyuncu veya stüdyo olmadan düz metinden yapay zeka '
            'sunucularıyla profesyonel eğitim ve pazarlama videoları oluşturmak '
            'için kullanılan bir yapay zeka video oluşturma platformudur.'
        ),
        'tutorial_link': 'https://www.synthesia.io/academy',
        'tool_link': 'https://www.synthesia.io',
    },
    'lemlist': {
        'name': 'LEMLIST',
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/lemlist.png',
        'bg_color': '#f7b731',
        'description': _(
            'Lemlist is a sales engagement platform with AI-powered email outreach '
            'that personalises campaigns at scale, automates follow-ups, '
            'and tracks replies across email, LinkedIn, and calls.'
        ),
        'description_tr': (
            'Lemlist, kampanyaları ölçekli olarak kişiselleştiren, takipleri otomatikleştiren '
            've e-posta, LinkedIn ile aramalar genelinde yanıtları izleyen yapay zeka '
            'destekli e-posta erişimine sahip bir satış katılım platformudur.'
        ),
        'tutorial_link': 'https://www.lemlist.com/academy',
        'tool_link': 'https://www.lemlist.com',
    },
}


def tool_detail(request, tool_slug):
    tool = TOOLS.get(tool_slug.lower(), {
        'name': tool_slug.upper(),
        'tags': ['TOOL', 'TUTORIAL'],
        'image': 'images/genel/default.png',
        'bg_color': '#333',
        'description': 'This tool helps you work smarter and faster using artificial intelligence.',
        'description_tr': 'Bu araç, yapay zeka kullanarak daha akıllı ve hızlı çalışmanıza yardımcı olur.',
        'tutorial_link': '',
        'tool_link': '',
    })
    return render(request, 'tool.html', {'tool': tool})
