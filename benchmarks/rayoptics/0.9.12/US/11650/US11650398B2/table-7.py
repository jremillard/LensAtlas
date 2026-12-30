"""Miniature camera lens, 6 elements, 6.33 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.31  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.0, 0.0027821, -0.077176, 0.28268, -0.61032, 0.78386, -0.59899, 0.2664, -0.0634, 0.0061874),
    2: (0.0, 0.0092846, -0.12277, 0.53429, -1.3799, 2.1275, -1.9513, 1.0442, -0.30154, 0.036323),
    3: (-0.1729, 0.0077474, 0.023642, -0.18443, 0.64502, -1.3649, 1.7785, -1.3767, 0.57211, -0.097813),
    4: (9.0961, -0.06168, -0.0046917, 0.82662, -3.1287, 5.9401, -6.6294, 4.3716, -1.569, 0.23486),
    5: (24.9691, -0.049856, 0.041513, 0.5854, -2.1516, 3.6856, -3.4958, 1.7837, -0.38375, 0.0),
    6: (3.4527, 0.0051814, 0.027266, -0.173, 1.9356, -8.0738, 17.781, -21.898, 14.444, -3.9993),
    8: (99.0, -0.098394, -0.20906, 1.3836, -4.8955, 11.248, -16.308, 14.567, -7.2455, 1.5204),
    9: (91.5521, -0.098057, -0.2197, 1.2809, -4.2287, 8.9521, -11.834, 9.482, -4.1753, 0.77041),
    10: (19.0387, 0.035429, -0.20079, 0.41183, -0.78207, 0.96056, -0.75671, 0.35837, -0.090744, 0.0093597),
    11: (0.0, 0.053318, -0.12563, 0.13361, -0.14483, 0.10398, -0.049644, 0.014785, -0.0023988, 0.0001594),
    12: (6.7017, -0.19279, 0.067324, -0.03249, 0.023506, -0.019166, 0.0080668, -0.001674, 0.00016819, -6.5788e-06),
    13: (-3.4883, -0.21526, 0.11898, -0.059071, 0.020815, -0.0050789, 0.00079234, -7.3065e-05, 3.5877e-06, -7.1888e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.3106, 0.2856, 1.55),  # 1
    (3.1181, 0.1, None),
    (1.8758, 0.6356, 1.55),
    (10.7737, 0.03, None),
    (6.4582, 0.285, 1.67),  # 5
    (2.4266, 0.2931, None),
    (0.0, 0.2893, None),
    (67.0594, 0.2375, 1.55),
    (15.5144, 0.8647, None),
    (-6.0924, 0.411, 1.67),  # 10
    (-3.5638, 0.4754, None),
    (11.3341, 0.3265, 1.55),
    (2.6914, 1.3512, None),
    (0.0, 0.21, 1.52),
    (0.0, 0.3051, None),  # 15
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
