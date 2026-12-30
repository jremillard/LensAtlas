"""Miniature camera lens, 7 elements, 5.26 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, -0.032528, -0.0040926, 0.00071847, 0.00098737, -0.0004261, 5.2201e-05, 1.4102e-05, -5.4708e-06, 4.955e-07),
    2: (-26.0247, 0.054871, -0.086857, 0.058911, -0.025731, 0.0075787, -0.0013799, 0.0001358, -5.4169e-06, -6.0225e-09),
    3: (-1.6655, 0.0034072, -0.0053566, -0.00070546, 0.0020464, -0.00080915, 0.00015065, -1.5039e-05, 7.7846e-07, -1.6453e-08),
    4: (-0.3781, 0.031549, -0.035512, 0.021249, -0.0092036, 0.0028706, -0.00060891, 8.1514e-05, -6.1199e-06, 1.9467e-07),
    5: (-12.4877, 0.032587, -0.024433, -0.0031275, 0.011767, -0.0077108, 0.0027347, -0.00056901, 6.4965e-05, -3.1295e-06),
    6: (-1.0, -0.072982, 0.069963, -0.069816, 0.0474, -0.020763, 0.0057798, -0.00098428, 9.3224e-05, -3.752e-06),
    7: (-24.6341, -0.030413, 0.014059, -0.016762, 0.020728, -0.01758, 0.0092847, -0.0029699, 0.00052215, -3.8142e-05),
    8: (-0.5482, -0.03554, -0.0021401, -0.0016821, 0.0095538, -0.0070108, 0.0023298, -0.00040578, 3.6108e-05, -1.2979e-06),
    9: (-1.0, 0.17696, -0.21111, 0.1937, -0.11209, 0.0423, -0.010466, 0.0016611, -0.00015593, 6.639e-06),
    10: (-1.0, 0.076882, -0.11121, 0.1102, -0.063878, 0.023186, -0.0053555, 0.00077353, -6.4354e-05, 2.3684e-06),
    11: (-7.607, -0.012094, -0.027205, 0.026204, -0.015075, 0.0051351, -0.0010587, 0.00012827, -8.2153e-06, 2.0871e-07),
    12: (0.9421, -0.0076858, -0.014308, 0.0047144, -0.001628, 0.00050385, -8.6319e-05, 7.6944e-06, -3.3831e-07, 5.7617e-09),
    13: (-2.4134, -0.059011, 0.010791, -0.0014246, 0.00075521, -0.00021587, 3.0297e-05, -2.2871e-06, 8.9719e-08, -1.4379e-09),
    14: (-0.7445, -0.054775, 0.014055, -0.0018535, 0.00010622, 1.7237e-07, -2.5102e-07, 5.0867e-10, 6.6698e-10, -1.7746e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.7098, 0.3, 1.62),  # 1
    (3.2193, 0.2745, None),
    (3.6222, 1.1592, 1.55),
    (-5.4068, 0.05, None),
    (2.716, 0.3, 1.68),  # 5
    (1.8481, 0.6056, None),
    (16.1141, 0.6225, 1.55),
    (-15.4373, 0.3342, None),
    (-1.3943, 0.3836, 1.67),
    (-1.8873, 0.05, None),  # 10
    (2.4111, 0.6677, 1.55),
    (18.7278, 0.8911, None),
    (-3.7483, 0.5, 1.54),
    (6.771, 0.5015, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.4, None),  # 16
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
