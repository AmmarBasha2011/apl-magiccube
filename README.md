Last updated: 2026-12-04

# مكتبة magiccube للغة APL

مكتبة magiccube للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `magiccube`.

## التثبيت

```
عمار مكتبة تحميل magiccube
```

أو من داخل مشروعك:

```apl
استورد magiccube
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `magiccube`، فلازم تكون متسطبة:

```
pip install magiccube
```

## الكلمات اللي بتضيفها

**61 عنصراً عربياً** (الدوال: 54، الثوابت: 7).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ماجيكوب_سولفير_باسيك_باسيك_سولفير_باسيك_سولفير` | `magiccube.solver.basic.basic_solver.BasicSolver` | دالة |
| `ماجيكوب_سولفير_باسيك_باسيك_سولفير_باسيك_سولفير_سولف` | `magiccube.solver.basic.basic_solver.BasicSolver.solve` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_استثناء` | `magiccube.solver.basic.solver_base.SolverException` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_ستاج` | `magiccube.solver.basic.solver_base.SolverStage` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_ستاج_جلب_موفيس` | `magiccube.solver.basic.solver_base.SolverStage.get_moves` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط` | `magiccube.solver.basic.solver_base.Condition` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_اكتيون` | `magiccube.solver.basic.solver_base.ConditionAction` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_اكتيون_هل_طابق` | `magiccube.solver.basic.solver_base.ConditionAction.is_match` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_بوسيتيون_إلى_كورد` | `magiccube.solver.basic.solver_base.Condition.position_to_coord` | دالة |
| `ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_هل_طابق` | `magiccube.solver.basic.solver_base.Condition.is_match` | دالة |
| `ماجيكوب_كوب_أساس_بيك_نوع` | `magiccube.cube_base.PieceType` | دالة |
| `ماجيكوب_كوب_أساس_فاك` | `magiccube.cube_base.Face` | دالة |
| `ماجيكوب_كوب_أساس_فاك_إنشاء` | `magiccube.cube_base.Face.create` | دالة |
| `ماجيكوب_كوب_أساس_فاك_جلب_اكسيس` | `magiccube.cube_base.Face.get_axis` | دالة |
| `ماجيكوب_كوب_أساس_كوب_استثناء` | `magiccube.cube_base.CubeException` | دالة |
| `ماجيكوب_كوب_أساس_كولور` | `magiccube.cube_base.Color` | دالة |
| `ماجيكوب_كوب_أساس_كولور_إنشاء` | `magiccube.cube_base.Color.create` | دالة |
| `ماجيكوب_كوب_برينت_تيرمينال` | `magiccube.cube_print.Terminal` | دالة |
| `ماجيكوب_كوب_برينت_كوب_برينت_نص` | `magiccube.cube_print.CubePrintStr` | دالة |
| `ماجيكوب_كوب_برينت_كوب_برينت_نص_برينت_كوب` | `magiccube.cube_print.CubePrintStr.print_cube` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك` | `magiccube.cube_piece.CubePiece` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولور` | `magiccube.cube_piece.CubePiece.get_piece_color` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولورس` | `magiccube.cube_piece.CubePiece.get_piece_colors` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولورس_نص` | `magiccube.cube_piece.CubePiece.get_piece_colors_str` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_نوع` | `magiccube.cube_piece.CubePiece.get_piece_type` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_دوّر_بيك` | `magiccube.cube_piece.CubePiece.rotate_piece` | دالة |
| `ماجيكوب_كوب_بيك_كوب_بيك_ضبط_بيك_كولور` | `magiccube.cube_piece.CubePiece.set_piece_color` | دالة |
| `ماجيكوب_كوب_كوب` | `magiccube.cube.Cube` | دالة |
| `ماجيكوب_كوب_كوب_اعكس_هيستوري` | `magiccube.cube.Cube.reverse_history` | دالة |
| `ماجيكوب_كوب_كوب_تشيك_كونسيستينسي` | `magiccube.cube.Cube.check_consistency` | دالة |
| `ماجيكوب_كوب_كوب_جد_بيك` | `magiccube.cube.Cube.find_piece` | دالة |
| `ماجيكوب_كوب_كوب_جلب` | `magiccube.cube.Cube.get` | دالة |
| `ماجيكوب_كوب_كوب_جلب_بيك` | `magiccube.cube.Cube.get_piece` | دالة |
| `ماجيكوب_كوب_كوب_جلب_فاك` | `magiccube.cube.Cube.get_face` | دالة |
| `ماجيكوب_كوب_كوب_جلب_فاك_فلات` | `magiccube.cube.Cube.get_face_flat` | دالة |
| `ماجيكوب_كوب_كوب_جلب_كل_بيسيس` | `magiccube.cube.Cube.get_all_pieces` | دالة |
| `ماجيكوب_كوب_كوب_جلب_كل_فاسيس` | `magiccube.cube.Cube.get_all_faces` | دالة |
| `ماجيكوب_كوب_كوب_جلب_كوسيمبا_فاسيليت_بوسيتيونس` | `magiccube.cube.Cube.get_kociemba_facelet_positions` | دالة |
| `ماجيكوب_كوب_كوب_جلب_كوسيمبا_فاسيليت_كولورس` | `magiccube.cube.Cube.get_kociemba_facelet_colors` | دالة |
| `ماجيكوب_كوب_كوب_جينيرات_عشوائي_موفيس` | `magiccube.cube.Cube.generate_random_moves` | دالة |
| `ماجيكوب_كوب_كوب_دوّر` | `magiccube.cube.Cube.rotate` | دالة |
| `ماجيكوب_كوب_كوب_ريسيت` | `magiccube.cube.Cube.reset` | دالة |
| `ماجيكوب_كوب_كوب_سكرامبل` | `magiccube.cube.Cube.scramble` | دالة |
| `ماجيكوب_كوب_كوب_ضبط` | `magiccube.cube.Cube.set` | دالة |
| `ماجيكوب_كوب_كوب_هل_دون` | `magiccube.cube.Cube.is_done` | دالة |
| `ماجيكوب_كوب_كوب_هيستوري` | `magiccube.cube.Cube.history` | دالة |
| `ماجيكوب_كوب_كوب_وندو` | `magiccube.cube.Cube.undo` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف` | `magiccube.cube_move.CubeMove` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_إنشاء` | `magiccube.cube_move.CubeMove.create` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_اعكس` | `magiccube.cube_move.CubeMove.reverse` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_نوع` | `magiccube.cube_move.CubeMoveType` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_نوع_إنشاء` | `magiccube.cube_move.CubeMoveType.create` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_نوع_جلب_اكسيس` | `magiccube.cube_move.CubeMoveType.get_axis` | دالة |
| `ماجيكوب_كوب_موف_كوب_موف_نوع_هل_كوب_روتاتيون` | `magiccube.cube_move.CubeMoveType.is_cube_rotation` | دالة |
| `ماجيكوب_كوب_برينت_C_BLUE` | `magiccube.cube_print.C_BLUE` | ثابت |
| `ماجيكوب_كوب_برينت_C_GREEN` | `magiccube.cube_print.C_GREEN` | ثابت |
| `ماجيكوب_كوب_برينت_C_RED` | `magiccube.cube_print.C_RED` | ثابت |
| `ماجيكوب_كوب_برينت_C_RESET` | `magiccube.cube_print.C_RESET` | ثابت |
| `ماجيكوب_كوب_برينت_C_WHITE` | `magiccube.cube_print.C_WHITE` | ثابت |
| `ماجيكوب_كوب_برينت_C_ورانج` | `magiccube.cube_print.C_ORANGE` | ثابت |
| `ماجيكوب_كوب_برينت_C_يلو` | `magiccube.cube_print.C_YELLOW` | ثابت |
