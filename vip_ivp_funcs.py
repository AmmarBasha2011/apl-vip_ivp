"""مولّد تلقائياً — مكتبة vip_ivp لـ APL.

مكتبة vip_ivp للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vip_ivp، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VIP_IVP_FUNCS = {
    "فيب_يفب_أساس_استدعاء_نمط": "vip_ivp.base.CallMode",
    "فيب_يفب_أساس_اكتيون": "vip_ivp.base.Action",
    "فيب_يفب_أساس_تيمبورال_فار": "vip_ivp.base.TemporalVar",
    "فيب_يفب_أساس_تيمبورال_فار_إلى_بلوت": "vip_ivp.base.TemporalVar.to_plot",
    "فيب_يفب_أساس_تيمبورال_فار_امسح": "vip_ivp.base.TemporalVar.clear",
    "فيب_يفب_أساس_تيمبورال_فار_ديريفاتيف": "vip_ivp.base.TemporalVar.derivative",
    "فيب_يفب_أساس_تيمبورال_فار_ديليد": "vip_ivp.base.TemporalVar.delayed",
    "فيب_يفب_أساس_تيمبورال_فار_ساف": "vip_ivp.base.TemporalVar.save",
    "فيب_يفب_أساس_تيمبورال_فار_عناصر": "vip_ivp.base.TemporalVar.items",
    "فيب_يفب_أساس_تيمبورال_فار_فروم_سيناريو": "vip_ivp.base.TemporalVar.from_scenario",
    "فيب_يفب_أساس_تيمبورال_فار_كروسيس": "vip_ivp.base.TemporalVar.crosses",
    "فيب_يفب_أساس_تيمبورال_فار_م": "vip_ivp.base.TemporalVar.m",
    "فيب_يفب_أساس_تيمبورال_فار_مفاتيح": "vip_ivp.base.TemporalVar.keys",
    "فيب_يفب_أساس_تيمبورال_فار_وهير": "vip_ivp.base.temporal_var_where",
    "فيب_يفب_أساس_جلب_يكسبريسيون": "vip_ivp.base.get_expression",
    "فيب_يفب_أساس_سولفير": "vip_ivp.base.Solver",
    "فيب_يفب_أساس_سولفير_امسح": "vip_ivp.base.Solver.clear",
    "فيب_يفب_أساس_سولفير_بلوت": "vip_ivp.base.Solver.plot",
    "فيب_يفب_أساس_سولفير_جلب_يفينتس": "vip_ivp.base.Solver.get_events",
    "فيب_يفب_أساس_سولفير_سولف": "vip_ivp.base.Solver.solve",
    "فيب_يفب_أساس_سولفير_يكسبلور": "vip_ivp.base.Solver.explore",
    "فيب_يفب_أساس_سولفير_ينتيجرات": "vip_ivp.base.Solver.integrate",
    "فيب_يفب_أساس_كروس_تريجير_فار": "vip_ivp.base.CrossTriggerVar",
    "فيب_يفب_أساس_كروس_تريجير_فار_يفالوات": "vip_ivp.base.CrossTriggerVar.evaluate",
    "فيب_يفب_أساس_كونفيرت_ارجس_إلى_اكتيون": "vip_ivp.base.convert_args_to_action",
    "فيب_يفب_أساس_كونفيرت_ارجس_إلى_تيمبورال_فار": "vip_ivp.base.convert_args_to_temporal_var",
    "فيب_يفب_أساس_لوب_نود": "vip_ivp.base.LoopNode",
    "فيب_يفب_أساس_لوب_نود_لوب_ينتو": "vip_ivp.base.LoopNode.loop_into",
    "فيب_يفب_أساس_لوب_نود_هل_فاليد": "vip_ivp.base.LoopNode.is_valid",
    "فيب_يفب_أساس_يفينت": "vip_ivp.base.Event",
    "فيب_يفب_أساس_يفينت_امسح": "vip_ivp.base.Event.clear",
    "فيب_يفب_أساس_يفينت_يكسيكوت_اكتيون": "vip_ivp.base.Event.execute_action",
    "فيب_يفب_أساس_ينتيجراتيد_فار": "vip_ivp.base.IntegratedVar",
    "فيب_يفب_أساس_ينتيجراتيد_فار_ريسيت_عند": "vip_ivp.base.IntegratedVar.reset_on",
    "فيب_يفب_ابي_إنشاء_سيناريو": "vip_ivp.api.create_scenario",
    "فيب_يفب_ابي_امسح": "vip_ivp.api.clear",
    "فيب_يفب_ابي_بلوت": "vip_ivp.api.plot",
    "فيب_يفب_ابي_تيرمينات_عند": "vip_ivp.api.terminate_on",
    "فيب_يفب_ابي_تيمبورال": "vip_ivp.api.temporal",
    "فيب_يفب_ابي_جديد_سيستيم": "vip_ivp.api.new_system",
    "فيب_يفب_ابي_جلب_فار": "vip_ivp.api.get_var",
    "فيب_يفب_ابي_جلب_وقت_فاريابل": "vip_ivp.api.get_time_variable",
    "فيب_يفب_ابي_سولف": "vip_ivp.api.solve",
    "فيب_يفب_ابي_ف": "vip_ivp.api.f",
    "فيب_يفب_ابي_لوب_نود": "vip_ivp.api.loop_node",
    "فيب_يفب_ابي_مهلة_تريجير": "vip_ivp.api.timeout_trigger",
    "فيب_يفب_ابي_وهير": "vip_ivp.api.where",
    "فيب_يفب_ابي_يكسبلور": "vip_ivp.api.explore",
    "فيب_يفب_ابي_يكسبورت_إلى_دف": "vip_ivp.api.export_to_df",
    "فيب_يفب_ابي_يكسبورت_ملف": "vip_ivp.api.export_file",
    "فيب_يفب_ابي_يكسيكوت_عند": "vip_ivp.api.execute_on",
    "فيب_يفب_ابي_ينتيجرات": "vip_ivp.api.integrate",
    "فيب_يفب_ابي_ينتيرفال_تريجير": "vip_ivp.api.interval_trigger",
    "فيب_يفب_سولفير_وتيلس_جد_اكتيف_يفينتس": "vip_ivp.solver_utils.find_active_events",
    "فيب_يفب_سولفير_وتيلس_جد_اكتيف_يفينتس_ين_ستيب": "vip_ivp.solver_utils.find_active_events_in_step",
    "فيب_يفب_سولفير_وتيلس_سولف_يفينت_يكواتيون": "vip_ivp.solver_utils.solve_event_equation",
    "فيب_يفب_سولفير_وتيلس_هاندل_يفينتس": "vip_ivp.solver_utils.handle_events",
    "فيب_يفب_سولفير_وتيلس_هل_ديسكريت": "vip_ivp.solver_utils.is_discrete",
    "فيب_يفب_سولفير_وتيلس_ود_نتيجة": "vip_ivp.solver_utils.OdeResult",
    "فيب_يفب_وتيلس_أضف_نيسيساري_براكيتس": "vip_ivp.utils.add_necessary_brackets",
    "فيب_يفب_وتيلس_تشيك_يف_فيكتوريزيد": "vip_ivp.utils.check_if_vectorized",
    "فيب_يفب_وتيلس_شيفت_اري": "vip_ivp.utils.shift_array",
    "فيب_يفب_وتيلس_فيكتوريز_ساورك": "vip_ivp.utils.vectorize_source",
    "فيب_يفب_وتيلس_كونفيرت_إلى_نص": "vip_ivp.utils.convert_to_string",
    "فيب_يفب_وتيلس_هل_كوستوم_كلاس": "vip_ivp.utils.is_custom_class",
    "فيب_يفب_وتيلس_وبيراتور_استدعاء": "vip_ivp.utils.operator_call",
}

VIP_IVP_CONSTS = {
    "فيب_يفب_أساس_EPS": "vip_ivp.base.EPS",
    "فيب_يفب_أساس_TYPE_تشيكينج": "vip_ivp.base.TYPE_CHECKING",
    "فيب_يفب_أساس_سولفير_كروسينج_توليرانك": "vip_ivp.base.Solver.CROSSING_TOLERANCE",
    "فيب_يفب_ابي_EPS": "vip_ivp.api.EPS",
    "فيب_يفب_ابي_TYPE_تشيكينج": "vip_ivp.api.TYPE_CHECKING",
    "فيب_يفب_سولفير_وتيلس_EPS": "vip_ivp.solver_utils.EPS",
    "فيب_يفب_سولفير_وتيلس_TYPE_تشيكينج": "vip_ivp.solver_utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['vip_ivp', 'vip_ivp.api', 'vip_ivp.base', 'vip_ivp.solver_utils', 'vip_ivp.utils']
IMPORT_CHECK = r"(?<![\w.])(?:vip_ivp)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VIP_IVP_HELP = [
    "# vip_ivp - مكتبة vip_ivp للغة APL",
]

_VIP_IVP_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vip_ivp_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VIP_IVP_CONSTS:
        return VIP_IVP_CONSTS[word]
    if word in VIP_IVP_FUNCS:
        return VIP_IVP_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VIP_IVP_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VIP_IVP_TOKEN.sub(_vip_ivp_replace, text)
