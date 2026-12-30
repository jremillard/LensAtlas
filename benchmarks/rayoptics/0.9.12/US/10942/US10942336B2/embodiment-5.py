"""Miniature camera lens, 7 elements, 4.2 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-12.2851, 0.22389, -0.32133, 0.3612, -0.23247, -0.13524, 0.42449, -0.39139, 0.17395, -0.030789),
    3: (-23.0113, -0.013201, -0.064667, 0.03629, 0.018157, -0.10151, 0.1773, -0.15917, 0.074216, -0.01384),
    4: (-23.1068, -0.044938, -0.032441, 0.010593, 0.054752, 0.041859, -0.17171, 0.16758, -0.075837, 0.014421),
    5: (-15.1951, -0.034899, -0.029639, 0.088746, -0.28783, 0.72344, -1.1002, 0.94713, -0.42815, 0.080086),
    6: (69.8873, -0.050328, 0.062748, -0.19712, 0.40869, -0.60395, 0.52034, -0.20816, 0.020875, 0.0043633),
    7: (-23.999, 0.083251, -0.09315, 0.057934, 0.23067, -0.97296, 1.7342, -1.665, 0.85567, -0.18361),
    8: (-52.5242, -0.061542, 0.055372, -0.2819, 1.0208, -2.287, 3.1275, -2.5839, 1.1871, -0.23134),
    9: (-99.0, -0.084358, -0.0059192, -0.0036638, 0.2336, -0.64246, 0.81359, -0.55072, 0.19603, -0.02983),
    10: (-99.0, -0.084433, 0.0019082, 0.0013044, 0.23395, -0.64394, 0.8136, -0.55072, 0.19603, -0.02983),
    11: (11045.8745, -0.082792, 0.018437, -0.10051, 0.29916, -0.39228, 0.28334, -0.11475, 0.024216, -0.0020641),
    12: (-135.6746, 0.182, -0.46263, 0.64872, -0.73116, 0.59189, -0.32168, 0.10927, -0.020657, 0.0016464),
    13: (-20.1757, 0.046129, -0.041219, -0.017894, 0.032261, -0.018501, 0.0058139, -0.0010507, 0.00010213, -4.1417e-06),
    14: (-2.1078, -0.28187, 0.17343, -0.087135, 0.034531, -0.0095202, 0.0017248, -0.00019646, 1.2845e-05, -3.7056e-07),
    15: (-4.7955, -0.12566, 0.064152, -0.026578, 0.0077326, -0.0015415, 0.00021718, -2.1832e-05, 1.4171e-06, -4.3005e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.2934, None),  # 1
    (1.8304, 0.4322, 1.54),
    (4.0276, 0.185, None),
    (4.9258, 0.4201, 1.54),
    (-7.1599, 0.03, None),  # 5
    (10.4965, 0.258, 1.66),
    (2.8078, 0.3186, None),
    (37.4082, 0.25, 1.64),
    (31.1665, 0.0785, None),
    (105.328, 0.4921, 1.64),  # 10
    (796.7761, 0.2861, None),
    (4.6874, 0.5767, 1.64),
    (6.91, 0.1788, None),
    (2.1365, 0.5716, 1.54),
    (1.355, 0.2726, None),  # 15
    (0.0, 0.3, 1.52),
    (0.0, 0.5497, None),
    (0.0, 0.013993, None),  # 18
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
