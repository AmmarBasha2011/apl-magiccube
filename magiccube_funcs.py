"""مولّد تلقائياً — مكتبة magiccube لـ APL.

مكتبة magiccube للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية magiccube، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MAGICCUBE_FUNCS = {
    "ماجيكوب_سولفير_باسيك_باسيك_سولفير_باسيك_سولفير": "magiccube.solver.basic.basic_solver.BasicSolver",
    "ماجيكوب_سولفير_باسيك_باسيك_سولفير_باسيك_سولفير_سولف": "magiccube.solver.basic.basic_solver.BasicSolver.solve",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_استثناء": "magiccube.solver.basic.solver_base.SolverException",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_ستاج": "magiccube.solver.basic.solver_base.SolverStage",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_سولفير_ستاج_جلب_موفيس": "magiccube.solver.basic.solver_base.SolverStage.get_moves",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط": "magiccube.solver.basic.solver_base.Condition",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_اكتيون": "magiccube.solver.basic.solver_base.ConditionAction",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_اكتيون_هل_طابق": "magiccube.solver.basic.solver_base.ConditionAction.is_match",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_بوسيتيون_إلى_كورد": "magiccube.solver.basic.solver_base.Condition.position_to_coord",
    "ماجيكوب_سولفير_باسيك_سولفير_أساس_شرط_هل_طابق": "magiccube.solver.basic.solver_base.Condition.is_match",
    "ماجيكوب_كوب_أساس_بيك_نوع": "magiccube.cube_base.PieceType",
    "ماجيكوب_كوب_أساس_فاك": "magiccube.cube_base.Face",
    "ماجيكوب_كوب_أساس_فاك_إنشاء": "magiccube.cube_base.Face.create",
    "ماجيكوب_كوب_أساس_فاك_جلب_اكسيس": "magiccube.cube_base.Face.get_axis",
    "ماجيكوب_كوب_أساس_كوب_استثناء": "magiccube.cube_base.CubeException",
    "ماجيكوب_كوب_أساس_كولور": "magiccube.cube_base.Color",
    "ماجيكوب_كوب_أساس_كولور_إنشاء": "magiccube.cube_base.Color.create",
    "ماجيكوب_كوب_برينت_تيرمينال": "magiccube.cube_print.Terminal",
    "ماجيكوب_كوب_برينت_كوب_برينت_نص": "magiccube.cube_print.CubePrintStr",
    "ماجيكوب_كوب_برينت_كوب_برينت_نص_برينت_كوب": "magiccube.cube_print.CubePrintStr.print_cube",
    "ماجيكوب_كوب_بيك_كوب_بيك": "magiccube.cube_piece.CubePiece",
    "ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولور": "magiccube.cube_piece.CubePiece.get_piece_color",
    "ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولورس": "magiccube.cube_piece.CubePiece.get_piece_colors",
    "ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_كولورس_نص": "magiccube.cube_piece.CubePiece.get_piece_colors_str",
    "ماجيكوب_كوب_بيك_كوب_بيك_جلب_بيك_نوع": "magiccube.cube_piece.CubePiece.get_piece_type",
    "ماجيكوب_كوب_بيك_كوب_بيك_دوّر_بيك": "magiccube.cube_piece.CubePiece.rotate_piece",
    "ماجيكوب_كوب_بيك_كوب_بيك_ضبط_بيك_كولور": "magiccube.cube_piece.CubePiece.set_piece_color",
    "ماجيكوب_كوب_كوب": "magiccube.cube.Cube",
    "ماجيكوب_كوب_كوب_اعكس_هيستوري": "magiccube.cube.Cube.reverse_history",
    "ماجيكوب_كوب_كوب_تشيك_كونسيستينسي": "magiccube.cube.Cube.check_consistency",
    "ماجيكوب_كوب_كوب_جد_بيك": "magiccube.cube.Cube.find_piece",
    "ماجيكوب_كوب_كوب_جلب": "magiccube.cube.Cube.get",
    "ماجيكوب_كوب_كوب_جلب_بيك": "magiccube.cube.Cube.get_piece",
    "ماجيكوب_كوب_كوب_جلب_فاك": "magiccube.cube.Cube.get_face",
    "ماجيكوب_كوب_كوب_جلب_فاك_فلات": "magiccube.cube.Cube.get_face_flat",
    "ماجيكوب_كوب_كوب_جلب_كل_بيسيس": "magiccube.cube.Cube.get_all_pieces",
    "ماجيكوب_كوب_كوب_جلب_كل_فاسيس": "magiccube.cube.Cube.get_all_faces",
    "ماجيكوب_كوب_كوب_جلب_كوسيمبا_فاسيليت_بوسيتيونس": "magiccube.cube.Cube.get_kociemba_facelet_positions",
    "ماجيكوب_كوب_كوب_جلب_كوسيمبا_فاسيليت_كولورس": "magiccube.cube.Cube.get_kociemba_facelet_colors",
    "ماجيكوب_كوب_كوب_جينيرات_عشوائي_موفيس": "magiccube.cube.Cube.generate_random_moves",
    "ماجيكوب_كوب_كوب_دوّر": "magiccube.cube.Cube.rotate",
    "ماجيكوب_كوب_كوب_ريسيت": "magiccube.cube.Cube.reset",
    "ماجيكوب_كوب_كوب_سكرامبل": "magiccube.cube.Cube.scramble",
    "ماجيكوب_كوب_كوب_ضبط": "magiccube.cube.Cube.set",
    "ماجيكوب_كوب_كوب_هل_دون": "magiccube.cube.Cube.is_done",
    "ماجيكوب_كوب_كوب_هيستوري": "magiccube.cube.Cube.history",
    "ماجيكوب_كوب_كوب_وندو": "magiccube.cube.Cube.undo",
    "ماجيكوب_كوب_موف_كوب_موف": "magiccube.cube_move.CubeMove",
    "ماجيكوب_كوب_موف_كوب_موف_إنشاء": "magiccube.cube_move.CubeMove.create",
    "ماجيكوب_كوب_موف_كوب_موف_اعكس": "magiccube.cube_move.CubeMove.reverse",
    "ماجيكوب_كوب_موف_كوب_موف_نوع": "magiccube.cube_move.CubeMoveType",
    "ماجيكوب_كوب_موف_كوب_موف_نوع_إنشاء": "magiccube.cube_move.CubeMoveType.create",
    "ماجيكوب_كوب_موف_كوب_موف_نوع_جلب_اكسيس": "magiccube.cube_move.CubeMoveType.get_axis",
    "ماجيكوب_كوب_موف_كوب_موف_نوع_هل_كوب_روتاتيون": "magiccube.cube_move.CubeMoveType.is_cube_rotation",
}

MAGICCUBE_CONSTS = {
    "ماجيكوب_كوب_برينت_C_BLUE": "magiccube.cube_print.C_BLUE",
    "ماجيكوب_كوب_برينت_C_GREEN": "magiccube.cube_print.C_GREEN",
    "ماجيكوب_كوب_برينت_C_RED": "magiccube.cube_print.C_RED",
    "ماجيكوب_كوب_برينت_C_RESET": "magiccube.cube_print.C_RESET",
    "ماجيكوب_كوب_برينت_C_WHITE": "magiccube.cube_print.C_WHITE",
    "ماجيكوب_كوب_برينت_C_ورانج": "magiccube.cube_print.C_ORANGE",
    "ماجيكوب_كوب_برينت_C_يلو": "magiccube.cube_print.C_YELLOW",
}

IMPORT_MODULES = ['magiccube', 'magiccube.cube', 'magiccube.cube_base', 'magiccube.cube_move', 'magiccube.cube_piece', 'magiccube.cube_print', 'magiccube.solver.basic.basic_solver', 'magiccube.solver.basic.solver_base']
IMPORT_CHECK = r"(?<![\w.])(?:magiccube)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MAGICCUBE_HELP = [
    "# magiccube - مكتبة magiccube للغة APL",
]

_MAGICCUBE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _magiccube_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MAGICCUBE_CONSTS:
        return MAGICCUBE_CONSTS[word]
    if word in MAGICCUBE_FUNCS:
        return MAGICCUBE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MAGICCUBE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MAGICCUBE_TOKEN.sub(_magiccube_replace, text)
