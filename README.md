Last updated: 2026-12-08

# مكتبة vip_ivp للغة APL

مكتبة vip_ivp للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `vip_ivp`.

## التثبيت

```
عمار مكتبة تحميل vip_ivp
```

أو من داخل مشروعك:

```apl
استورد vip_ivp
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `vip_ivp`، فلازم تكون متسطبة:

```
pip install vip_ivp
```

## الكلمات اللي بتضيفها

**73 عنصراً عربياً** (الدوال: 66، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فيب_يفب_أساس_استدعاء_نمط` | `vip_ivp.base.CallMode` | دالة |
| `فيب_يفب_أساس_اكتيون` | `vip_ivp.base.Action` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار` | `vip_ivp.base.TemporalVar` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_إلى_بلوت` | `vip_ivp.base.TemporalVar.to_plot` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_امسح` | `vip_ivp.base.TemporalVar.clear` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_ديريفاتيف` | `vip_ivp.base.TemporalVar.derivative` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_ديليد` | `vip_ivp.base.TemporalVar.delayed` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_ساف` | `vip_ivp.base.TemporalVar.save` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_عناصر` | `vip_ivp.base.TemporalVar.items` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_فروم_سيناريو` | `vip_ivp.base.TemporalVar.from_scenario` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_كروسيس` | `vip_ivp.base.TemporalVar.crosses` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_م` | `vip_ivp.base.TemporalVar.m` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_مفاتيح` | `vip_ivp.base.TemporalVar.keys` | دالة |
| `فيب_يفب_أساس_تيمبورال_فار_وهير` | `vip_ivp.base.temporal_var_where` | دالة |
| `فيب_يفب_أساس_جلب_يكسبريسيون` | `vip_ivp.base.get_expression` | دالة |
| `فيب_يفب_أساس_سولفير` | `vip_ivp.base.Solver` | دالة |
| `فيب_يفب_أساس_سولفير_امسح` | `vip_ivp.base.Solver.clear` | دالة |
| `فيب_يفب_أساس_سولفير_بلوت` | `vip_ivp.base.Solver.plot` | دالة |
| `فيب_يفب_أساس_سولفير_جلب_يفينتس` | `vip_ivp.base.Solver.get_events` | دالة |
| `فيب_يفب_أساس_سولفير_سولف` | `vip_ivp.base.Solver.solve` | دالة |
| `فيب_يفب_أساس_سولفير_يكسبلور` | `vip_ivp.base.Solver.explore` | دالة |
| `فيب_يفب_أساس_سولفير_ينتيجرات` | `vip_ivp.base.Solver.integrate` | دالة |
| `فيب_يفب_أساس_كروس_تريجير_فار` | `vip_ivp.base.CrossTriggerVar` | دالة |
| `فيب_يفب_أساس_كروس_تريجير_فار_يفالوات` | `vip_ivp.base.CrossTriggerVar.evaluate` | دالة |
| `فيب_يفب_أساس_كونفيرت_ارجس_إلى_اكتيون` | `vip_ivp.base.convert_args_to_action` | دالة |
| `فيب_يفب_أساس_كونفيرت_ارجس_إلى_تيمبورال_فار` | `vip_ivp.base.convert_args_to_temporal_var` | دالة |
| `فيب_يفب_أساس_لوب_نود` | `vip_ivp.base.LoopNode` | دالة |
| `فيب_يفب_أساس_لوب_نود_لوب_ينتو` | `vip_ivp.base.LoopNode.loop_into` | دالة |
| `فيب_يفب_أساس_لوب_نود_هل_فاليد` | `vip_ivp.base.LoopNode.is_valid` | دالة |
| `فيب_يفب_أساس_يفينت` | `vip_ivp.base.Event` | دالة |
| `فيب_يفب_أساس_يفينت_امسح` | `vip_ivp.base.Event.clear` | دالة |
| `فيب_يفب_أساس_يفينت_يكسيكوت_اكتيون` | `vip_ivp.base.Event.execute_action` | دالة |
| `فيب_يفب_أساس_ينتيجراتيد_فار` | `vip_ivp.base.IntegratedVar` | دالة |
| `فيب_يفب_أساس_ينتيجراتيد_فار_ريسيت_عند` | `vip_ivp.base.IntegratedVar.reset_on` | دالة |
| `فيب_يفب_ابي_إنشاء_سيناريو` | `vip_ivp.api.create_scenario` | دالة |
| `فيب_يفب_ابي_امسح` | `vip_ivp.api.clear` | دالة |
| `فيب_يفب_ابي_بلوت` | `vip_ivp.api.plot` | دالة |
| `فيب_يفب_ابي_تيرمينات_عند` | `vip_ivp.api.terminate_on` | دالة |
| `فيب_يفب_ابي_تيمبورال` | `vip_ivp.api.temporal` | دالة |
| `فيب_يفب_ابي_جديد_سيستيم` | `vip_ivp.api.new_system` | دالة |
| `فيب_يفب_ابي_جلب_فار` | `vip_ivp.api.get_var` | دالة |
| `فيب_يفب_ابي_جلب_وقت_فاريابل` | `vip_ivp.api.get_time_variable` | دالة |
| `فيب_يفب_ابي_سولف` | `vip_ivp.api.solve` | دالة |
| `فيب_يفب_ابي_ف` | `vip_ivp.api.f` | دالة |
| `فيب_يفب_ابي_لوب_نود` | `vip_ivp.api.loop_node` | دالة |
| `فيب_يفب_ابي_مهلة_تريجير` | `vip_ivp.api.timeout_trigger` | دالة |
| `فيب_يفب_ابي_وهير` | `vip_ivp.api.where` | دالة |
| `فيب_يفب_ابي_يكسبلور` | `vip_ivp.api.explore` | دالة |
| `فيب_يفب_ابي_يكسبورت_إلى_دف` | `vip_ivp.api.export_to_df` | دالة |
| `فيب_يفب_ابي_يكسبورت_ملف` | `vip_ivp.api.export_file` | دالة |
| `فيب_يفب_ابي_يكسيكوت_عند` | `vip_ivp.api.execute_on` | دالة |
| `فيب_يفب_ابي_ينتيجرات` | `vip_ivp.api.integrate` | دالة |
| `فيب_يفب_ابي_ينتيرفال_تريجير` | `vip_ivp.api.interval_trigger` | دالة |
| `فيب_يفب_سولفير_وتيلس_جد_اكتيف_يفينتس` | `vip_ivp.solver_utils.find_active_events` | دالة |
| `فيب_يفب_سولفير_وتيلس_جد_اكتيف_يفينتس_ين_ستيب` | `vip_ivp.solver_utils.find_active_events_in_step` | دالة |
| `فيب_يفب_سولفير_وتيلس_سولف_يفينت_يكواتيون` | `vip_ivp.solver_utils.solve_event_equation` | دالة |
| `فيب_يفب_سولفير_وتيلس_هاندل_يفينتس` | `vip_ivp.solver_utils.handle_events` | دالة |
| `فيب_يفب_سولفير_وتيلس_هل_ديسكريت` | `vip_ivp.solver_utils.is_discrete` | دالة |
| `فيب_يفب_سولفير_وتيلس_ود_نتيجة` | `vip_ivp.solver_utils.OdeResult` | دالة |
| `فيب_يفب_وتيلس_أضف_نيسيساري_براكيتس` | `vip_ivp.utils.add_necessary_brackets` | دالة |
| `فيب_يفب_وتيلس_تشيك_يف_فيكتوريزيد` | `vip_ivp.utils.check_if_vectorized` | دالة |
| `فيب_يفب_وتيلس_شيفت_اري` | `vip_ivp.utils.shift_array` | دالة |
| `فيب_يفب_وتيلس_فيكتوريز_ساورك` | `vip_ivp.utils.vectorize_source` | دالة |
| `فيب_يفب_وتيلس_كونفيرت_إلى_نص` | `vip_ivp.utils.convert_to_string` | دالة |
| `فيب_يفب_وتيلس_هل_كوستوم_كلاس` | `vip_ivp.utils.is_custom_class` | دالة |
| `فيب_يفب_وتيلس_وبيراتور_استدعاء` | `vip_ivp.utils.operator_call` | دالة |
| `فيب_يفب_أساس_EPS` | `vip_ivp.base.EPS` | ثابت |
| `فيب_يفب_أساس_TYPE_تشيكينج` | `vip_ivp.base.TYPE_CHECKING` | ثابت |
| `فيب_يفب_أساس_سولفير_كروسينج_توليرانك` | `vip_ivp.base.Solver.CROSSING_TOLERANCE` | ثابت |
| `فيب_يفب_ابي_EPS` | `vip_ivp.api.EPS` | ثابت |
| `فيب_يفب_ابي_TYPE_تشيكينج` | `vip_ivp.api.TYPE_CHECKING` | ثابت |
| `فيب_يفب_سولفير_وتيلس_EPS` | `vip_ivp.solver_utils.EPS` | ثابت |
| `فيب_يفب_سولفير_وتيلس_TYPE_تشيكينج` | `vip_ivp.solver_utils.TYPE_CHECKING` | ثابت |
