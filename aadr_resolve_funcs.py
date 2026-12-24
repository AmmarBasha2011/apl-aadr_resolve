"""مولّد تلقائياً — مكتبة aadr_resolve لـ APL.

مكتبة aadr_resolve للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aadr_resolve، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AADR_RESOLVE_FUNCS = {
    "ادر_ريسولف_أنواع_MID_بريدج": "aadr_resolve.types.MIDBridge",
    "ادر_ريسولف_أنواع_MID_بريدج_كانونيكال_يد": "aadr_resolve.types.MIDBridge.canonical_id",
    "ادر_ريسولف_أنواع_MID_بريدج_يفينتس_فور": "aadr_resolve.types.MIDBridge.events_for",
    "ادر_ريسولف_أنواع_MID_رينام_يفينت": "aadr_resolve.types.MIDRenameEvent",
    "ادر_ريسولف_أنواع_انو_ملف_معلومات": "aadr_resolve.types.AnnoFileInfo",
    "ادر_ريسولف_أنواع_جمّع_تشانج_كلاس": "aadr_resolve.types.GroupChangeClass",
    "ادر_ريسولف_أنواع_ديف_شغّل_سوماري": "aadr_resolve.types.DiffRunSummary",
    "ادر_ريسولف_أنواع_ديف_نتيجة": "aadr_resolve.types.DiffResult",
    "ادر_ريسولف_أنواع_ديف_نتيجة_إلى_قاموس": "aadr_resolve.types.DiffResult.to_dict",
    "ادر_ريسولف_أنواع_ديف_نتيجة_بريديكت_جسون_حجم_بايتات": "aadr_resolve.types.DiffResult.predict_json_size_bytes",
    "ادر_ريسولف_أنواع_ديف_نتيجة_سوماري_سطر": "aadr_resolve.types.DiffResult.summary_line",
    "ادر_ريسولف_أنواع_ديف_يفينت": "aadr_resolve.types.DiffEvent",
    "ادر_ريسولف_أنواع_ستشيما_كلاس": "aadr_resolve.types.SchemaClass",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف": "aadr_resolve.types.SchemaClassDef",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_ريسولفيد_كولومنس": "aadr_resolve.types.SchemaClassDef.resolved_columns",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_سيليكت_لياوت_فيرسيون": "aadr_resolve.types.SchemaClassDef.select_layout_version",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_فروم_قاموس": "aadr_resolve.types.SchemaClassDef.from_dict",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_كولومن_فور": "aadr_resolve.types.SchemaClassDef.column_for",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_ماتشيد_وفيريد_مفتاح": "aadr_resolve.types.SchemaClassDef.matched_override_key",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_وفيريد_كولومن": "aadr_resolve.types.SchemaClassDef.override_column",
    "ادر_ريسولف_أنواع_ستشيما_كلاس_ديف_يملك_فيلد": "aadr_resolve.types.SchemaClassDef.has_field",
    "ادر_ريسولف_أنواع_فيلد_مابينج": "aadr_resolve.types.FieldMapping",
    "ادر_ريسولف_أنواع_كوهورت_شغّل_سوماري": "aadr_resolve.types.CohortRunSummary",
    "ادر_ريسولف_أنواع_كوهورت_مانيفيست": "aadr_resolve.types.CohortManifest",
    "ادر_ريسولف_أنواع_لوكوب_رو_ريكورد": "aadr_resolve.types.LookupRowRecord",
    "ادر_ريسولف_أنواع_لوكوب_نتيجة": "aadr_resolve.types.LookupResult",
    "ادر_ريسولف_أنواع_لوكوب_نتيجة_إلى_قاموس": "aadr_resolve.types.LookupResult.to_dict",
    "ادر_ريسولف_أنواع_ليبراري_توكين": "aadr_resolve.types.LibraryToken",
    "ادر_ريسولف_أنواع_ليبراري_يدينتيتي_نتيجة": "aadr_resolve.types.LibraryIdentityResult",
    "ادر_ريسولف_أنواع_مانيفيست_رو": "aadr_resolve.types.ManifestRow",
    "ادر_ريسولف_أنواع_يكسيت_كود": "aadr_resolve.types.ExitCode",
    "ادر_ريسولف_اربط_كومبوت_اربط": "aadr_resolve.join.compute_join",
    "ادر_ريسولف_انوفرام_انو_فرام": "aadr_resolve.annoframe.AnnoFrame",
    "ادر_ريسولف_انوفرام_انو_فرام_إلى_قاموس": "aadr_resolve.annoframe.AnnoFrame.to_dict",
    "ادر_ريسولف_انوفرام_انو_فرام_ريسيت_كاتشيس": "aadr_resolve.annoframe.AnnoFrame.reset_caches",
    "ادر_ريسولف_انوفرام_انو_فرام_فروم_مسار": "aadr_resolve.annoframe.AnnoFrame.from_path",
    "ادر_ريسولف_انوفرام_انو_فرام_كوفيراج_فيا": "aadr_resolve.annoframe.AnnoFrame.coverage_via",
    "ادر_ريسولف_انوفرام_ينسور_فريد_فيرسيونس": "aadr_resolve.annoframe.ensure_unique_versions",
    "ادر_ريسولف_بريدج_حمّل_مانوال_بريدج": "aadr_resolve.bridge.load_manual_bridge",
    "ادر_ريسولف_بريدج_ديتيكت_بريدج": "aadr_resolve.bridge.detect_bridge",
    "ادر_ريسولف_بريدج_كومبوت_كانونيكال_فيرسيون": "aadr_resolve.bridge.compute_canonical_version",
    "ادر_ريسولف_بريدج_ميرج_ويث_وفيريديس": "aadr_resolve.bridge.merge_with_overrides",
    "ادر_ريسولف_تاريخ_نورم_إلى_صحيح_64_نولابل": "aadr_resolve.date_norm.to_int64_nullable",
    "ادر_ريسولف_تاريخ_نورم_إلى_صحيح_64_نولابل_ديفينسيف": "aadr_resolve.date_norm.to_int64_nullable_defensive",
    "ادر_ريسولف_جاتيس_تورنوفير_جات_نتيجة": "aadr_resolve.gates.TurnoverGateResult",
    "ادر_ريسولف_جاتيس_سوبستانتيف_ريجراوب_جات_نتيجة": "aadr_resolve.gates.SubstantiveRegroupGateResult",
    "ادر_ريسولف_جاتيس_فورمات_جات_ميساج": "aadr_resolve.gates.format_gate_message",
    "ادر_ريسولف_جاتيس_فورمات_سوبستانتيف_ريجراوب_ميساج": "aadr_resolve.gates.format_substantive_regroup_message",
    "ادر_ريسولف_جاتيس_فورمات_كوهورت_كوفيراج_ميساج": "aadr_resolve.gates.format_cohort_coverage_message",
    "ادر_ريسولف_جاتيس_كوهورت_كوفيراج_جات_نتيجة": "aadr_resolve.gates.CohortCoverageGateResult",
    "ادر_ريسولف_جاتيس_يفالوات_تورنوفير_ديف": "aadr_resolve.gates.evaluate_turnover_diff",
    "ادر_ريسولف_جاتيس_يفالوات_تورنوفير_كوهورت": "aadr_resolve.gates.evaluate_turnover_cohort",
    "ادر_ريسولف_جاتيس_يفالوات_سوبستانتيف_ريجراوب_جات": "aadr_resolve.gates.evaluate_substantive_regroup_gate",
    "ادر_ريسولف_جاتيس_يفالوات_كوهورت_كوفيراج_جات": "aadr_resolve.gates.evaluate_cohort_coverage_gate",
    "ادر_ريسولف_جمّع_كلاسيفير_سوجيست_جمّع_ليفت": "aadr_resolve.group_classifier.suggest_group_lift",
    "ادر_ريسولف_جمّع_كلاسيفير_كلاسيفي_جمّع_تشانج": "aadr_resolve.group_classifier.classify_group_change",
    "ادر_ريسولف_جمّع_كلاسيفير_كلاسيفي_كل": "aadr_resolve.group_classifier.classify_all",
    "ادر_ريسولف_ديف_بويلد_ديف_شغّل_سوماري": "aadr_resolve.diff.build_diff_run_summary",
    "ادر_ريسولف_ديف_تكرار_ريبورت_روس": "aadr_resolve.diff.iter_report_rows",
    "ادر_ريسولف_ديف_كومبوت_ديف": "aadr_resolve.diff.compute_diff",
    "ادر_ريسولف_ريبورتينج_اكتب_ريبورت_تسف": "aadr_resolve.reporting.write_report_tsv",
    "ادر_ريسولف_ريبورتينج_اكتب_ريبورت_جسون_سوماري": "aadr_resolve.reporting.write_report_json_summary",
    "ادر_ريسولف_ريبورتينج_اكتب_كوهورت_تسف": "aadr_resolve.reporting.write_cohort_tsv",
    "ادر_ريسولف_ريبورتينج_اكتب_كوهورت_جسون": "aadr_resolve.reporting.write_cohort_json",
    "ادر_ريسولف_ريبورتينج_فورمات_ستداوت_سوماري": "aadr_resolve.reporting.format_stdout_summary",
    "ادر_ريسولف_ريسولف_جينيتيك_يدس": "aadr_resolve.resolve_genetic_ids",
    "ادر_ريسولف_ريسولف_ماستير_يدس": "aadr_resolve.resolve_master_ids",
    "ادر_ريسولف_ستشيما_حمّل_ستشيما": "aadr_resolve.schema.load_schema",
    "ادر_ريسولف_ستشيما_حمّل_كل_ستشيماس": "aadr_resolve.schema.load_all_schemas",
    "ادر_ريسولف_ستشيما_ديتيكت_كلاس": "aadr_resolve.schema.detect_class",
    "ادر_ريسولف_ستشيما_ديسبلي_نورماليز": "aadr_resolve.schema.display_normalize",
    "ادر_ريسولف_ستشيما_فاليدات_فيرسيون_وفيريديس": "aadr_resolve.schema.validate_version_overrides",
    "ادر_ريسولف_ستشيما_نورماليز_هيدير": "aadr_resolve.schema.normalize_header",
    "ادر_ريسولف_فاليدات_جراوبس_جمّع_فاليداتيون_عنصر": "aadr_resolve.validate_groups.GroupValidationItem",
    "ادر_ريسولف_فاليدات_جراوبس_جمّع_فاليداتيون_نتيجة": "aadr_resolve.validate_groups.GroupValidationResult",
    "ادر_ريسولف_فاليدات_جراوبس_فاليدات_جراوبس": "aadr_resolve.validate_groups.validate_groups",
    "ادر_ريسولف_فيرسيون_ينفيرينك_كروس_تشيك_اجينست_ستشيما": "aadr_resolve.version_inference.cross_check_against_schema",
    "ادر_ريسولف_فيرسيون_ينفيرينك_لابيل_إلى_كولومن_بريفيكس": "aadr_resolve.version_inference.label_to_column_prefix",
    "ادر_ريسولف_فيرسيون_ينفيرينك_ينفير_فيرسيون_لابيل": "aadr_resolve.version_inference.infer_version_label",
    "ادر_ريسولف_كلي_مين": "aadr_resolve.cli.main",
    "ادر_ريسولف_كوفيراج_نورم_ريسولف_كوفيراج": "aadr_resolve.coverage_norm.resolve_coverage",
    "ادر_ريسولف_كوهورت_بارس_كوهورت_ملف": "aadr_resolve.cohort.parse_cohort_file",
    "ادر_ريسولف_كوهورت_بروباجات_لابيلس": "aadr_resolve.cohort.propagate_labels",
    "ادر_ريسولف_كوهورت_بويلد_كوهورت_شغّل_سوماري": "aadr_resolve.cohort.build_cohort_run_summary",
    "ادر_ريسولف_كوهورت_بويلد_مانيفيست": "aadr_resolve.cohort.build_manifest",
    "ادر_ريسولف_كوهورت_ديتيكت_كوهورت_فيرسيون": "aadr_resolve.cohort.detect_cohort_version",
    "ادر_ريسولف_لودير_اقرأ_انو": "aadr_resolve.loader.read_anno",
    "ادر_ريسولف_لوكوب_لوكوب_سينجل": "aadr_resolve.lookup.lookup_single",
    "ادر_ريسولف_ليبراري_توكين_اطوِ_إلى_ينديفيدوال": "aadr_resolve.library_token.collapse_to_individual",
    "ادر_ريسولف_ليبراري_توكين_بارس_جيد": "aadr_resolve.library_token.parse_gid",
    "ادر_ريسولف_ليبراري_توكين_بويلد_كل_ليبراري_يدينتيتيس": "aadr_resolve.library_token.build_all_library_identities",
    "ادر_ريسولف_ليبراري_توكين_بويلد_ليبراري_يدينتيتي": "aadr_resolve.library_token.build_library_identity",
    "ادر_ريسولف_ليبراري_توكين_فيرسيون_صف": "aadr_resolve.library_token.version_tuple",
    "ادر_ريسولف_يرورس_IO_فيلور": "aadr_resolve.errors.IOFailure",
    "ادر_ريسولف_يرورس_ادر_ريسولف_خطأ": "aadr_resolve.errors.AadrResolveError",
    "ادر_ريسولف_يرورس_ستشيما_ديتيكتيون_خطأ": "aadr_resolve.errors.SchemaDetectionError",
    "ادر_ريسولف_يرورس_فاليداتيون_خطأ": "aadr_resolve.errors.ValidationError",
    "ادر_ريسولف_يرورس_كوليسيون_ديتيكتيد": "aadr_resolve.errors.CollisionDetected",
    "ادر_ريسولف_يرورس_ميسينج_ناتيف_فيلد_خطأ": "aadr_resolve.errors.MissingNativeFieldError",
    "ادر_ريسولف_يرورس_وساج_خطأ": "aadr_resolve.errors.UsageError",
    "ادر_ريسولف_يرورس_ينفاريانت_فيولاتيون": "aadr_resolve.errors.InvariantViolation",
}

AADR_RESOLVE_CONSTS = {
    "ادر_ريسولف_TYPE_تشيكينج": "aadr_resolve.TYPE_CHECKING",
    "ادر_ريسولف_أنواع_يكسيت_كود_IO_فيلور": "aadr_resolve.types.ExitCode.IO_FAILURE",
    "ادر_ريسولف_أنواع_يكسيت_كود_OK": "aadr_resolve.types.ExitCode.OK",
    "ادر_ريسولف_أنواع_يكسيت_كود_USAGE_ERROR": "aadr_resolve.types.ExitCode.USAGE_ERROR",
    "ادر_ريسولف_أنواع_يكسيت_كود_فاليداتيون_فيلور": "aadr_resolve.types.ExitCode.VALIDATION_FAILURE",
    "ادر_ريسولف_أنواع_يكسيت_كود_ينفاريانت_فيولاتيون": "aadr_resolve.types.ExitCode.INVARIANT_VIOLATION",
    "ادر_ريسولف_ريبورتينج_TSV_NULL_سينتينيل": "aadr_resolve.reporting.TSV_NULL_SENTINEL",
    "ادر_ريسولف_كوفيراج_نورم_PANEL_كارديناليتي_1240K": "aadr_resolve.coverage_norm.PANEL_CARDINALITY_1240K",
    "ادر_ريسولف_كوفيراج_نورم_TYPE_تشيكينج": "aadr_resolve.coverage_norm.TYPE_CHECKING",
    "ادر_ريسولف_كوماندس_ديف_كمد_SIZE_WARN_ثريشولد_BYTES": "aadr_resolve.commands.diff_cmd.SIZE_WARN_THRESHOLD_BYTES",
    "ادر_ريسولف_لودير_TYPE_تشيكينج": "aadr_resolve.loader.TYPE_CHECKING",
}

IMPORT_MODULES = ['aadr_resolve', 'aadr_resolve.annoframe', 'aadr_resolve.bridge', 'aadr_resolve.cli', 'aadr_resolve.cohort', 'aadr_resolve.commands.diff_cmd', 'aadr_resolve.coverage_norm', 'aadr_resolve.date_norm', 'aadr_resolve.diff', 'aadr_resolve.errors', 'aadr_resolve.gates', 'aadr_resolve.group_classifier', 'aadr_resolve.join', 'aadr_resolve.library_token', 'aadr_resolve.loader', 'aadr_resolve.lookup', 'aadr_resolve.reporting', 'aadr_resolve.schema', 'aadr_resolve.types', 'aadr_resolve.validate_groups', 'aadr_resolve.version_inference']
IMPORT_CHECK = r"(?<![\w.])(?:aadr_resolve)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AADR_RESOLVE_HELP = [
    "# aadr_resolve - مكتبة aadr_resolve للغة APL",
]

_AADR_RESOLVE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aadr_resolve_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AADR_RESOLVE_CONSTS:
        return AADR_RESOLVE_CONSTS[word]
    if word in AADR_RESOLVE_FUNCS:
        return AADR_RESOLVE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AADR_RESOLVE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AADR_RESOLVE_TOKEN.sub(_aadr_resolve_replace, text)
