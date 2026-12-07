"""مولّد تلقائياً — مكتبة spm_calculator لـ APL.

مكتبة spm_calculator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spm_calculator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPM_CALCULATOR_FUNCS = {
    "سبم_كالكولاتور_اكس_فوريكاست_أضف_فهرس_توبكود_دياجنوستيكس": "spm_calculator.acs_forecast.add_index_topcode_diagnostics",
    "سبم_كالكولاتور_اكس_فوريكاست_بروجيكت_اكس_نوافذ": "spm_calculator.acs_forecast.project_acs_windows",
    "سبم_كالكولاتور_اكس_فوريكاست_بويلد_نافذة": "spm_calculator.acs_forecast.build_window",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_ابلي_بوما_حدّث": "spm_calculator.acs_forecast_sources.apply_puma_update",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_حمّل_بومس_ريكوردس": "spm_calculator.acs_forecast_sources.load_pums_records",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_حمّل_ساورك_بوندل": "spm_calculator.acs_forecast_sources.load_source_bundle",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_حمّل_هيستوريكال_ساورك_بوندل": "spm_calculator.acs_forecast_sources.load_historical_source_bundle",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_شا_256_ملف": "spm_calculator.acs_forecast_sources.sha256_file",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_فيريفي_ملف": "spm_calculator.acs_forecast_sources.verify_file",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_نورماليز_هاوسينج": "spm_calculator.acs_forecast_sources.normalize_housing",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_نورماليزاتيون_لوجيك_شا_256": "spm_calculator.acs_forecast_sources.normalization_logic_sha256",
    "سبم_كالكولاتور_اكس_فوريكاست_سوماريز_نافذة": "spm_calculator.acs_forecast.summarize_window",
    "سبم_كالكولاتور_اكس_فوريكاست_ويغتيد_وسيط": "spm_calculator.acs_forecast.weighted_median",
    "سبم_كالكولاتور_اكس_فوريكاست_يفالوات_ينديسيس": "spm_calculator.acs_forecast.evaluate_indices",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير": "spm_calculator.axiom_adapter.AxiomSPMAdapter",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير_ابلي_إلى_فرام": "spm_calculator.axiom_adapter.AxiomSPMAdapter.apply_to_frame",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير_بويلد_بوندل": "spm_calculator.axiom_adapter.AxiomSPMAdapter.build_bundle",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير_كابابيليتيس": "spm_calculator.axiom_adapter.AxiomSPMAdapter.capabilities",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير_كالكولات": "spm_calculator.axiom_adapter.AxiomSPMAdapter.calculate",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_SPM_ادابتير_يكسيكوت_بوندل": "spm_calculator.axiom_adapter.AxiomSPMAdapter.execute_bundle",
    "سبم_كالكولاتور_اكسيوم_ادابتير_اكسيوم_رونتيم_خطأ": "spm_calculator.axiom_adapter.AxiomRuntimeError",
    "سبم_كالكولاتور_اكسيوم_ادابتير_ماك_ريكويست": "spm_calculator.axiom_adapter.make_request",
    "سبم_كالكولاتور_اكسيوم_ادابتير_يكسبورت_بويلد_سبيك": "spm_calculator.axiom_adapter.export_build_spec",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_افيلابل_سيريس": "spm_calculator.published_thresholds.get_available_series",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_افيلابل_يرس": "spm_calculator.published_thresholds.get_available_years",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_بوبليشيد_ثريشولدس": "spm_calculator.published_thresholds.get_published_thresholds",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_تينور_شاريس": "spm_calculator.published_thresholds.get_tenure_shares",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_ثريشولد_ويث_ميتاداتا": "spm_calculator.published_thresholds.get_threshold_with_metadata",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_ستاندارد_يرورس": "spm_calculator.published_thresholds.get_standard_errors",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_سيريس_بروفينانك": "spm_calculator.published_thresholds.get_series_provenance",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_جلب_لاتيست_بوبليشيد_سنة": "spm_calculator.published_thresholds.get_latest_published_year",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسي_ينجين_SPM_بروفيدير": "spm_calculator.policyengine_adapter.PolicyEngineSPMProvider",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسي_ينجين_SPM_بروفيدير_بروفينانك": "spm_calculator.policyengine_adapter.PolicyEngineSPMProvider.provenance",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسي_ينجين_SPM_بروفيدير_سنابشوت": "spm_calculator.policyengine_adapter.PolicyEngineSPMProvider.snapshot",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسي_ينجين_SPM_بروفيدير_سنة_ميتاداتا": "spm_calculator.policyengine_adapter.PolicyEngineSPMProvider.year_metadata",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسي_ينجين_SPM_بروفيدير_كالكولات_ونيت": "spm_calculator.policyengine_adapter.PolicyEngineSPMProvider.calculate_unit",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بوليسينجين_اماونت": "spm_calculator.policyengine_adapter.policyengine_amount",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بويلد_بوليسينجين_ريفورم": "spm_calculator.policyengine_adapter.build_policyengine_reform",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_بويلد_بوليسينجين_فاريابليس": "spm_calculator.policyengine_adapter.build_policyengine_variables",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_رونتيم_فيرسيونس": "spm_calculator.policyengine_adapter.runtime_versions",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_فاليدات_بوليسينجين_ينبوتس": "spm_calculator.policyengine_adapter.validate_policyengine_inputs",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست": "spm_calculator.rolling_forecast.SPMForecast",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_إلى_قاموس": "spm_calculator.rolling_forecast.SPMForecast.to_dict",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_اريس_فور_سنة": "spm_calculator.rolling_forecast.SPMForecast.areas_for_year",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_جيوجرافي_عامل": "spm_calculator.rolling_forecast.SPMForecast.geography_factor",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_ريسولف_كاونتي": "spm_calculator.rolling_forecast.SPMForecast.resolve_county",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_فروم_قاموس": "spm_calculator.rolling_forecast.SPMForecast.from_dict",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_كالكولات_ونيت": "spm_calculator.rolling_forecast.SPMForecast.calculate_unit",
    "سبم_كالكولاتور_رولينج_فوريكاست_SPM_فوريكاست_ينتري": "spm_calculator.rolling_forecast.SPMForecast.entry",
    "سبم_كالكولاتور_رولينج_فوريكاست_حمّل_فوريكاست": "spm_calculator.rolling_forecast.load_forecast",
    "سبم_كالكولاتور_رولينج_فوريكاست_سيل_فوريكاست": "spm_calculator.rolling_forecast.seal_forecast",
    "سبم_كالكولاتور_رولينج_فوريكاست_فوريكاست_ديجيست": "spm_calculator.rolling_forecast.forecast_digest",
    "سبم_كالكولاتور_ريليس_SPM_ريليس": "spm_calculator.release.SPMRelease",
    "سبم_كالكولاتور_ريليس_SPM_ريليس_إلى_قاموس": "spm_calculator.release.SPMRelease.to_dict",
    "سبم_كالكولاتور_ريليس_SPM_ريليس_جيوجرافي_عامل": "spm_calculator.release.SPMRelease.geography_factor",
    "سبم_كالكولاتور_ريليس_SPM_ريليس_فروم_قاموس": "spm_calculator.release.SPMRelease.from_dict",
    "سبم_كالكولاتور_ريليس_SPM_ريليس_كالكولات_ونيت": "spm_calculator.release.SPMRelease.calculate_unit",
    "سبم_كالكولاتور_ريليس_SPM_ريليس_ينتري": "spm_calculator.release.SPMRelease.entry",
    "سبم_كالكولاتور_ريليس_SPM_ونيت": "spm_calculator.release.SPMUnit",
    "سبم_كالكولاتور_ريليس_حمّل_ريليس": "spm_calculator.release.load_release",
    "سبم_كالكولاتور_ريليس_ريليس_ديجيست": "spm_calculator.release.release_digest",
    "سبم_كالكولاتور_ريليس_سيل_ريليس": "spm_calculator.release.seal_release",
    "سبم_كالكولاتور_ريليس_كانونيكال_بايتات": "spm_calculator.release.canonical_bytes",
    "سبم_كالكولاتور_ريليس_يكويفالينك_عامل": "spm_calculator.release.equivalence_factor",
    "سبم_كالكولاتور_سي_ثريشولد_بلس_كوارتير_نافذة": "spm_calculator.ce_threshold.bls_quarter_window",
    "سبم_كالكولاتور_سي_ثريشولد_بوندل_ورل": "spm_calculator.ce_threshold.bundle_url",
    "سبم_كالكولاتور_سي_ثريشولد_جلب_بوبليشيد_ثريشولدس": "spm_calculator.ce_threshold.get_published_thresholds",
    "سبم_كالكولاتور_سي_ثريشولد_جلب_تينور_نوع": "spm_calculator.ce_threshold.get_tenure_type",
    "سبم_كالكولاتور_سي_ثريشولد_حمّل_سي_كوارتير": "spm_calculator.ce_threshold.load_ce_quarter",
    "سبم_كالكولاتور_سي_ثريشولد_حمّل_سي_كوارتيرس": "spm_calculator.ce_threshold.load_ce_quarters",
    "سبم_كالكولاتور_سي_ثريشولد_دونلود_سي_بومد_يرس": "spm_calculator.ce_threshold.download_ce_pumd_years",
    "سبم_كالكولاتور_سي_ثريشولد_دونلود_سي_بوندل": "spm_calculator.ce_threshold.download_ce_bundle",
    "سبم_كالكولاتور_سي_ثريشولد_دونلود_سي_فملي": "spm_calculator.ce_threshold.download_ce_fmli",
    "سبم_كالكولاتور_سي_ثريشولد_ريبليكات_ثريشولدس": "spm_calculator.ce_threshold.replicate_thresholds",
    "سبم_كالكولاتور_سي_ثريشولد_كالكولات_أساس_ثريشولدس": "spm_calculator.ce_threshold.calculate_base_thresholds",
    "سبم_كالكولاتور_سي_ثريشولد_كالكولات_فكسوتي": "spm_calculator.ce_threshold.calculate_fcsuti",
    "سبم_كالكولاتور_سي_ثريشولد_كونستروكت_نورماليزيد_يكسبينديتوريس": "spm_calculator.ce_threshold.construct_normalized_expenditures",
    "سبم_كالكولاتور_سي_ثريشولد_نورماليز_سي_عينة": "spm_calculator.ce_threshold.normalize_ce_sample",
    "سبم_كالكولاتور_سي_ثريشولد_يستيمات_ثريشولدس": "spm_calculator.ce_threshold.estimate_thresholds",
    "سبم_كالكولاتور_سي_فوريكاست_بروجيكت_سي_نافذة": "spm_calculator.ce_forecast.project_ce_window",
    "سبم_كالكولاتور_سي_فوريكاست_بويلد_سي_فوريكاست": "spm_calculator.ce_forecast.build_ce_forecast",
    "سبم_كالكولاتور_سي_فوريكاست_حمّل_وبسيرفيد_سي": "spm_calculator.ce_forecast.load_observed_ce",
    "سبم_كالكولاتور_سي_فوريكاست_سي_هاوسينج_شاريس": "spm_calculator.ce_forecast.ce_housing_shares",
    "سبم_كالكولاتور_سي_فوريكاست_فوريكاست_فروم_فراميس": "spm_calculator.ce_forecast.forecast_from_frames",
    "سبم_كالكولاتور_سي_فوريكاست_فيت_ريل_جروث": "spm_calculator.ce_forecast.fit_real_growth",
    "سبم_كالكولاتور_سي_فوريكاست_كوريكتيد_بوبليشيد_ثريشولدس": "spm_calculator.ce_forecast.corrected_published_thresholds",
    "سبم_كالكولاتور_سي_فوريكاست_مدّد_كبي_سيريس": "spm_calculator.ce_forecast.extend_cpi_series",
    "سبم_كالكولاتور_سي_فوريكاست_يفالوات_سي_باكتيست": "spm_calculator.ce_forecast.evaluate_ce_backtest",
    "سبم_كالكولاتور_فاليداتيون_سبم_ثريشولد_طابق": "spm_calculator.validation.spm_threshold_match",
    "سبم_كالكولاتور_فاليداتيون_سبم_ونيت_يد_طابق": "spm_calculator.validation.spm_unit_id_match",
    "سبم_كالكولاتور_فكسوتي_كبي_جلب_باكاجيد_كبي_سيريس": "spm_calculator.fcsuti_cpi.get_packaged_cpi_series",
    "سبم_كالكولاتور_فكسوتي_كبي_جلب_فكسوتي_كبي": "spm_calculator.fcsuti_cpi.get_fcsuti_cpi",
    "سبم_كالكولاتور_فكسوتي_كبي_جلب_فكسوتي_ينفلاتيون_عامل": "spm_calculator.fcsuti_cpi.get_fcsuti_inflation_factor",
    "سبم_كالكولاتور_فكسوتي_كبي_فيتش_بلس_كبي_سيريس": "spm_calculator.fcsuti_cpi.fetch_bls_cpi_series",
    "سبم_كالكولاتور_فكسوتي_كبي_كومبوت_فكسوتي_ويغتس_فروم_سي": "spm_calculator.fcsuti_cpi.compute_fcsuti_weights_from_ce",
    "سبم_كالكولاتور_فكسوتي_كبي_كومبين_كبي_سيريس": "spm_calculator.fcsuti_cpi.combine_cpi_series",
    "سبم_كالكولاتور_فوريكاست_ينبوتس_بروجيكتيون_راتيس": "spm_calculator.forecast_inputs.projection_rates",
    "سبم_كالكولاتور_فوريكاست_ينبوتس_حمّل_هوريزون_ينبوتس": "spm_calculator.forecast_inputs.load_horizon_inputs",
    "سبم_كالكولاتور_كلي_مين": "spm_calculator.cli.main",
    "سبم_كالكولاتور_ميكروكوسم_ادابتير_ابلي_فوريكاست_إلى_فرام": "spm_calculator.microcosm_adapter.apply_forecast_to_frame",
    "سبم_كالكولاتور_ميكروكوسم_ادابتير_بريبار_فرام_ينبوتس": "spm_calculator.microcosm_adapter.prepare_frame_inputs",
    "سبم_كالكولاتور_ميكروكوسم_ادابتير_سوماريز_سبم_ونيتس": "spm_calculator.microcosm_adapter.summarize_spm_units",
    "سبم_كالكولاتور_ميكروكوسم_ادابتير_فرام_SPM_ينبوتس": "spm_calculator.microcosm_adapter.FrameSPMInputs",
    "سبم_كالكولاتور_ونيتس_سبم_ونيت_يد": "spm_calculator.units.spm_unit_id",
    "سبم_كالكولاتور_يرورس_SPM_ينبوت_خطأ": "spm_calculator.errors.SPMInputError",
    "سبم_كالكولاتور_يرورس_SPM_ينبوت_خطأ_إلى_قاموس": "spm_calculator.errors.SPMInputError.to_dict",
    "سبم_كالكولاتور_يكويفالينك_سكال_سبم_يكويفالينك_سكال": "spm_calculator.equivalence_scale.spm_equivalence_scale",
    "سبم_كالكولاتور_يكويفالينك_سكال_يكويفالينك_سكال_فروم_بيرسونس": "spm_calculator.equivalence_scale.equivalence_scale_from_persons",
}

SPM_CALCULATOR_CONSTS = {
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_CPI_ريسيبت_شا256": "spm_calculator.acs_forecast_sources.CPI_RECEIPT_SHA256",
    "سبم_كالكولاتور_اكس_فوريكاست_ساورسيس_بوندل_شا256": "spm_calculator.acs_forecast_sources.BUNDLE_SHA256",
    "سبم_كالكولاتور_اكس_فوريكاست_سوبورت_ثريشولد": "spm_calculator.acs_forecast.SUPPORT_THRESHOLD",
    "سبم_كالكولاتور_اكسيوم_ادابتير_افتراضي_MAX_ادولتس": "spm_calculator.axiom_adapter.DEFAULT_MAX_ADULTS",
    "سبم_كالكولاتور_اكسيوم_ادابتير_افتراضي_MAX_تشيلدرين": "spm_calculator.axiom_adapter.DEFAULT_MAX_CHILDREN",
    "سبم_كالكولاتور_اكسيوم_ادابتير_بوفيرتي_ID": "spm_calculator.axiom_adapter.POVERTY_ID",
    "سبم_كالكولاتور_اكسيوم_ادابتير_ثريشولد_ID": "spm_calculator.axiom_adapter.THRESHOLD_ID",
    "سبم_كالكولاتور_اكسيوم_ادابتير_ساورك_هيدير": "spm_calculator.axiom_adapter.SOURCE_HEADER",
    "سبم_كالكولاتور_اكسيوم_ادابتير_مودول_ID": "spm_calculator.axiom_adapter.MODULE_ID",
    "سبم_كالكولاتور_اكسيوم_ادابتير_ميثود": "spm_calculator.axiom_adapter.METHOD",
    "سبم_كالكولاتور_اكسيوم_ادابتير_هاوسينج_ID": "spm_calculator.axiom_adapter.HOUSING_ID",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_افتراضي_سيريس": "spm_calculator.published_thresholds.DEFAULT_SERIES",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_لاتيست_بوبليشيد_YEAR": "spm_calculator.published_thresholds.LATEST_PUBLISHED_YEAR",
    "سبم_كالكولاتور_بوبليشيد_ثريشولدس_ليجاسي_سيريس": "spm_calculator.published_thresholds.LEGACY_SERIES",
    "سبم_كالكولاتور_بوليسينجين_ادابتير_TYPE_تشيكينج": "spm_calculator.policyengine_adapter.TYPE_CHECKING",
    "سبم_كالكولاتور_رولينج_فوريكاست_افتراضي_فوريكاست": "spm_calculator.rolling_forecast.DEFAULT_FORECAST",
    "سبم_كالكولاتور_رولينج_فوريكاست_ميثود": "spm_calculator.rolling_forecast.METHOD",
    "سبم_كالكولاتور_ريليس_افتراضي_ريليس": "spm_calculator.release.DEFAULT_RELEASE",
    "سبم_كالكولاتور_ريليس_ستشيما_فيرسيون": "spm_calculator.release.SCHEMA_VERSION",
    "سبم_كالكولاتور_سي_ثريشولد_CE_PUMD_BASE_URL": "spm_calculator.ce_threshold.CE_PUMD_BASE_URL",
    "سبم_كالكولاتور_سي_ثريشولد_FOOD_AT_HOME_جروسيري_SHARE": "spm_calculator.ce_threshold.FOOD_AT_HOME_GROCERY_SHARE",
    "سبم_كالكولاتور_سي_ثريشولد_ريفيرينك_RAW_SCALE": "spm_calculator.ce_threshold.REFERENCE_RAW_SCALE",
    "سبم_كالكولاتور_سي_ثريشولد_وسيط_SHARE": "spm_calculator.ce_threshold.MEDIAN_SHARE",
    "سبم_كالكولاتور_سي_ثريشولد_وسيط_SHARE_PRE_كوريكتيون": "spm_calculator.ce_threshold.MEDIAN_SHARE_PRE_CORRECTION",
    "سبم_كالكولاتور_سي_فوريكاست_ALL_ITEMS_CPI": "spm_calculator.ce_forecast.ALL_ITEMS_CPI",
    "سبم_كالكولاتور_سي_فوريكاست_TREND_شرينكاج": "spm_calculator.ce_forecast.TREND_SHRINKAGE",
    "سبم_كالكولاتور_سي_فوريكاست_ينفورماتيون_DATE": "spm_calculator.ce_forecast.INFORMATION_DATE",
    "سبم_كالكولاتور_يكويفالينك_سكال_TYPE_تشيكينج": "spm_calculator.equivalence_scale.TYPE_CHECKING",
    "سبم_كالكولاتور_يكويفالينك_سكال_ريفيرينك_RAW_SCALE": "spm_calculator.equivalence_scale.REFERENCE_RAW_SCALE",
}

IMPORT_MODULES = ['spm_calculator', 'spm_calculator.acs_forecast', 'spm_calculator.acs_forecast_sources', 'spm_calculator.axiom_adapter', 'spm_calculator.ce_forecast', 'spm_calculator.ce_threshold', 'spm_calculator.cli', 'spm_calculator.equivalence_scale', 'spm_calculator.errors', 'spm_calculator.fcsuti_cpi', 'spm_calculator.forecast_inputs', 'spm_calculator.microcosm_adapter', 'spm_calculator.policyengine_adapter', 'spm_calculator.published_thresholds', 'spm_calculator.release', 'spm_calculator.rolling_forecast', 'spm_calculator.units', 'spm_calculator.validation']
IMPORT_CHECK = r"(?<![\w.])(?:spm_calculator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPM_CALCULATOR_HELP = [
    "# spm_calculator - مكتبة spm_calculator للغة APL",
]

_SPM_CALCULATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spm_calculator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPM_CALCULATOR_CONSTS:
        return SPM_CALCULATOR_CONSTS[word]
    if word in SPM_CALCULATOR_FUNCS:
        return SPM_CALCULATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPM_CALCULATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPM_CALCULATOR_TOKEN.sub(_spm_calculator_replace, text)
