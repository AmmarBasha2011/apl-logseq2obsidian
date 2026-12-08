"""مولّد تلقائياً — مكتبة logseq2obsidian لـ APL.

مكتبة src للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية src، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGSEQ2OBSIDIAN_FUNCS = {
    "سرك_UI_لودير_UI_لودير": "src.UILoader.UILoader",
    "سرك_UI_لودير_UI_لودير_حمّل": "src.UILoader.UILoader.load",
    "سرك_ديتيكتور_ديتيكت_دنس_بويسونينج": "src.detector.detect_dns_poisoning",
    "سرك_ديتيكتور_هل_فاليد_يب": "src.detector.is_valid_ip",
    "سرك_ريبورت_جينيراتور_جينيرات_بدف_ريبورت": "src.report_generator.generate_pdf_report",
    "سرك_فيلينام_بروسيسور_تيست_فيلينام_بروسيسينج": "src.filename_processor.test_filename_processing",
    "سرك_فيلينام_بروسيسور_فيلينام_بروسيسور": "src.filename_processor.FilenameProcessor",
    "سرك_فيلينام_بروسيسور_فيلينام_بروسيسور_بروسيس_باج_لينك": "src.filename_processor.FilenameProcessor.process_page_link",
    "سرك_فيلينام_بروسيسور_فيلينام_بروسيسور_بروسيس_فيلينام": "src.filename_processor.FilenameProcessor.process_filename",
    "سرك_فيلينام_بروسيسور_فيلينام_بروسيسور_جلب_كونفيرسيون_مابينج": "src.filename_processor.FilenameProcessor.get_conversion_mapping",
    "سرك_لوجسيق_بارسير_لوجسيق_بارسير": "src.logseq_parser.LogseqParser",
    "سرك_لوجسيق_بارسير_لوجسيق_بارسير_بارس_كونتينت": "src.logseq_parser.LogseqParser.parse_content",
    "سرك_لوجسيق_بارسير_لوجسيق_بارسير_بارس_ملف": "src.logseq_parser.LogseqParser.parse_file",
    "سرك_لوجسيق_بارسير_لوجسيق_بارسير_جلب_إحصاءات": "src.logseq_parser.LogseqParser.get_statistics",
    "سرك_لوجسيق_بارسير_لوجسيق_بلوك": "src.logseq_parser.LogseqBlock",
    "سرك_لوجسيق_بارسير_لوجسيق_ريفيرينك": "src.logseq_parser.LogseqReference",
    "سرك_لوجسيق_بارسير_لوجسيق_ميتا_بروبيرتي": "src.logseq_parser.LogseqMetaProperty",
    "سرك_ملف_ماناجير_ملف_ماناجير": "src.file_manager.FileManager",
    "سرك_ملف_ماناجير_ملف_ماناجير_إنشاء_كونفيرسيون_ريبورت": "src.file_manager.FileManager.create_conversion_report",
    "سرك_ملف_ماناجير_ملف_ماناجير_اكتب_ملف": "src.file_manager.FileManager.write_file",
    "سرك_ملف_ماناجير_ملف_ماناجير_انسخ_اسيتس": "src.file_manager.FileManager.copy_assets",
    "سرك_ملف_ماناجير_ملف_ماناجير_جلب_اسيت_باثس": "src.file_manager.FileManager.get_asset_paths",
    "سرك_ملف_ماناجير_ملف_ماناجير_قائمة_لوجسيق_فيليس": "src.file_manager.FileManager.list_logseq_files",
    "سرك_مين_مين": "src.main.main",
    "سرك_و_لوجيك_U_لوجيك": "src.u_logic.ULogic",
    "سرك_و_لوجيك_U_لوجيك_سيتوب_كونيكتيونس": "src.u_logic.ULogic.setup_connections",
    "سرك_و_لوجيك_U_لوجيك_عند_بوتون_كليكيد": "src.u_logic.ULogic.on_button_clicked",
    "سرك_و_لوجيك_U_لوجيك_عند_بوش_بوتون_كليكيد": "src.u_logic.ULogic.on_pushButton_clicked",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير": "src.obsidian_formatter.ObsidianFormatter",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_جلب_كونفيرسيون_سوماري": "src.obsidian_formatter.ObsidianFormatter.get_conversion_summary",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_جينيرات_فيلينام": "src.obsidian_formatter.ObsidianFormatter.generate_filename",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_ديتيكت_كاتيجوري_فولدير": "src.obsidian_formatter.ObsidianFormatter.detect_category_folder",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_فورمات_كونتينت": "src.obsidian_formatter.ObsidianFormatter.format_content",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_كوليكت_بدف_هيغليغتس": "src.obsidian_formatter.ObsidianFormatter.collect_pdf_highlights",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_كوليكت_بلوك_مابينجس": "src.obsidian_formatter.ObsidianFormatter.collect_block_mappings",
    "سرك_وبسيديان_فورماتير_وبسيديان_فورماتير_كوليكت_ريفيرينسيد_ويدس": "src.obsidian_formatter.ObsidianFormatter.collect_referenced_uuids",
    "سرك_وتيلس_إنشاء_بروجريس_بار": "src.utils.create_progress_bar",
    "سرك_وتيلس_جينيرات_فريد_يد": "src.utils.generate_unique_id",
    "سرك_وتيلس_ديتيكت_ملف_ينكودينج": "src.utils.detect_file_encoding",
    "سرك_وتيلس_فاليدات_ماركدون_سينتاكس": "src.utils.validate_markdown_syntax",
    "سرك_وتيلس_فورمات_ملف_حجم": "src.utils.format_file_size",
    "سرك_وتيلس_كالكولات_ملف_إحصاءات": "src.utils.calculate_file_stats",
    "سرك_وتيلس_كلين_فيلينام": "src.utils.clean_filename",
    "سرك_وتيلس_نورماليز_باج_اسم": "src.utils.normalize_page_name",
    "سرك_وتيلس_يكستراكت_تاجس_فروم_كونتينت": "src.utils.extract_tags_from_content",
}

LOGSEQ2OBSIDIAN_CONSTS = {
    "سرك_فيلينام_بروسيسور_فيلينام_بروسيسور_ريبلاسيمينت_CHAR": "src.filename_processor.FilenameProcessor.REPLACEMENT_CHAR",
}

IMPORT_MODULES = ['src', 'src.UILoader', 'src.detector', 'src.file_manager', 'src.filename_processor', 'src.logseq_parser', 'src.main', 'src.obsidian_formatter', 'src.report_generator', 'src.u_logic', 'src.utils']
IMPORT_CHECK = r"(?<![\w.])(?:src)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGSEQ2OBSIDIAN_HELP = [
    "# logseq2obsidian - مكتبة src للغة APL",
]

_LOGSEQ2OBSIDIAN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logseq2obsidian_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGSEQ2OBSIDIAN_CONSTS:
        return LOGSEQ2OBSIDIAN_CONSTS[word]
    if word in LOGSEQ2OBSIDIAN_FUNCS:
        return LOGSEQ2OBSIDIAN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGSEQ2OBSIDIAN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGSEQ2OBSIDIAN_TOKEN.sub(_logseq2obsidian_replace, text)
