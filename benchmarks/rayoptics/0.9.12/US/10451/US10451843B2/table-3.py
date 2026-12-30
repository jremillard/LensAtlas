"""Miniature camera lens, 5 elements, 2.5 mm, f/1.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.090164107, 0.013605078, 0.378689763, -1.012204898, 1.415387113, -1.094807662, 0.405256515, -0.024110342, -0.017089044),
    2: (0.0, -0.390753084, 0.210490962, 6.503072125, -43.15082046, 148.8035799, -305.5670979, 373.8740318, -251.5163493, 71.69692671),
    4: (-0.885643473, -0.36364479, 1.279135352, -7.831679985, 41.43851016, -145.652801, 321.7372032, -430.8108498, 319.6009991, -101.1274401),
    5: (-3.204409128, -0.025654748, -1.419730925, 10.35840038, -45.6136814, 128.2737197, -230.7770068, 255.4477096, -157.4967178, 40.82407651),
    6: (0.0, -0.046075572, 0.056085558, -4.586040109, 40.91596869, -177.6437825, 440.4871781, -636.7399937, 500.7978193, -165.9719091),
    8: (0.0, -0.043221787, -0.465350436, 1.734367196, -4.97992594, 13.08410323, -18.36279043, 12.23441959, -3.196718867, 0.0),
    9: (-6.18082836, -1.515481844, 7.667730336, -30.68849364, 84.63073419, -156.3603438, 189.889622, -143.3290289, 60.34770407, -10.78021256),
    10: (3.316851548, -0.51536832, 0.892980365, -1.216638787, 1.335038884, -1.080279942, 0.601057367, -0.214757048, 0.044028423, -0.003919356),
    11: (-5.827272075, -0.299415707, 0.471822376, -0.584513552, 0.514552915, -0.312248805, 0.126326232, -0.032314339, 0.004711768, -0.000298245),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.475, 1.5448),  # 1
    (4.998, 0.308, None),
    (0.0, -0.13, None),
    (1.139, 0.562, 1.5448),
    (-3.268, 0.025, None),  # 5
    (4.342, 0.2, 1.63972),
    (1.462, 0.54, None),
    (-2.019, 0.558, 1.5448),
    (-0.571, 0.025, None),
    (3.976, 0.341, 1.5448),  # 10
    (0.58, 0.257, None),
    (0.0, 0.33, 1.5168),
    (0.0, 0.51, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
