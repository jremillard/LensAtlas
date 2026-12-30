"""Miniature camera lens, 7 elements, 9.03 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.44  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-4.6495, 0.020323, -0.0024556, 0.00043782, 2.1149e-05, -4.2306e-05, 1.3677e-05, -2.3565e-06, 2.2092e-07, -1.0646e-08),
    3: (16.3983, -0.0029439, 0.0012174, -0.00081748, 0.00064385, -0.00036937, 0.00013044, -2.7183e-05, 3.064e-06, -1.4504e-07),
    4: (71.4587, -0.00082396, 0.0018261, 0.00021431, -0.00049089, 0.00026918, -7.5962e-05, 1.2247e-05, -1.034e-06, 3.494e-08),
    5: (6.7559, 0.0015788, 0.0023672, -0.00063293, 0.00054402, -0.00038287, 0.00018169, -4.7099e-05, 6.1925e-06, -2.9019e-07),
    6: (93.0053, -0.0066647, -0.0025794, 0.0065325, -0.0073403, 0.0050059, -0.0021185, 0.00054252, -7.6905e-05, 4.6313e-06),
    7: (71.4407, -0.0089582, 0.0014634, -0.00056025, 5.322e-05, 0.00010892, -7.5008e-05, 1.9719e-05, -2.2334e-06, 5.6593e-08),
    8: (6.957, -0.018814, 0.0039019, -0.0058455, 0.0051082, -0.0030697, 0.0011994, -0.00029121, 3.9687e-05, -2.3103e-06),
    9: (82.9598, -0.019984, 0.0057682, -0.0055329, 0.0035248, -0.0015737, 0.00046862, -8.7655e-05, 9.2931e-06, -4.1974e-07),
    10: (39.1754, -0.018821, 0.0052325, -0.001286, 0.00014182, 6.8341e-06, -4.8725e-06, 7.405e-07, -5.1477e-08, 1.3734e-09),
    11: (-62.2225, -0.020392, 0.0052264, -0.0010074, 0.00012951, -1.0737e-05, 5.452e-07, -1.3049e-08, -8.9314e-11, 7.7952e-12),
    12: (-2.9272, -0.010653, 0.00023837, 0.00017628, -5.2678e-05, 8.2689e-06, -9.3173e-07, 6.7285e-08, -2.586e-09, 3.9673e-11),
    13: (-25.2823, -0.00074001, -0.0010193, 0.00020576, -8.9191e-06, -1.9825e-06, 2.9006e-07, -1.6152e-08, 4.2115e-10, -4.2543e-12),
    14: (-4.1699, -0.020819, 0.0032618, -0.00024274, 1.0889e-05, -3.1016e-07, 5.5552e-09, -5.831e-11, 2.957e-13, -3.4635e-16),
    15: (-97.6327, -0.011832, 0.0014488, -9.3527e-05, 2.7135e-06, 1.6609e-08, -3.7835e-09, 1.1653e-10, -1.5697e-12, 8.1117e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.9657, None),  # 1
    (3.0783, 1.147, 1.55),
    (14.1823, 0.1475, None),
    (23.0766, 0.4, 1.67),
    (8.1864, 0.4741, None),  # 5
    (20.9684, 0.4, 1.55),
    (17.8466, 0.4356, None),
    (39.7089, 0.4076, 1.67),
    (26.1456, 0.5699, None),
    (20.2753, 0.7242, 1.65),  # 10
    (13.8263, 0.7904, None),
    (6.3362, 1.0133, 1.55),
    (-34.7218, 1.7712, None),
    (-4.3073, 0.6882, 1.54),
    (11.4674, 0.5129, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.3008, None),  # 17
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
