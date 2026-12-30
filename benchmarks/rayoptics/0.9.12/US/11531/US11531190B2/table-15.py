"""Miniature camera lens, 7 elements, 4.4 mm, f/1.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0668, -0.0051631, 0.0014943, -0.00088473, -0.00046599, -0.00027075, -8.6328e-05, -5.3698e-05, -2.0992e-05, -1.2432e-05),
    2: (4.1159, -0.11447, 0.018177, -0.0035558, 0.00071944, 3.4704e-05, 0.00015512, -0.00012756, 4.2638e-05, -9.9213e-07),
    3: (-99.0, 0.026012, -0.0082174, 0.0057441, 0.0010511, 0.00083901, 0.00035854, -0.00011561, 0.00013216, -2.3581e-05),
    4: (99.0, 0.02994, -0.02868, 0.010713, -0.0016821, 0.0011777, -0.00010124, 5.0228e-05, 0.00011115, 7.5729e-07),
    5: (0.136, -0.44312, 0.0080262, 0.0020541, -0.0027638, 0.00037715, -0.00023562, -7.5357e-05, 5.5374e-05, 4.5178e-07),
    6: (-0.0195, -0.34607, 0.016723, -0.00083075, -0.00021929, 0.000139, 0.00011745, -7.5062e-05, 3.6036e-05, -4.1768e-07),
    7: (-62.3105, -0.012622, -0.031759, -0.0015117, 0.00040824, 0.0007683, 0.00033805, 8.4764e-05, 3.1133e-05, -1.0192e-05),
    8: (4.5988, -0.086019, -0.039909, -0.0070185, 0.00012458, -5.1219e-05, -7.9231e-05, 4.4334e-05, -9.945e-06, 7.0478e-06),
    9: (0.1271, -0.58707, 0.057616, 0.0009092, 0.0034801, -0.00017144, -0.00086815, -0.00012687, 7.0357e-05, 2.7687e-05),
    10: (0.0316, -0.72091, 0.065701, 0.0024995, 0.0023913, 0.00051537, -0.00092836, -0.00014738, -3.1865e-05, 3.1702e-05),
    11: (25.0898, 0.10622, -0.0026533, 0.0079578, -0.0048379, 8.0308e-05, 0.00010026, -7.3815e-05, 6.9806e-05, 8.6322e-05),
    12: (-1.4128, 0.27819, 0.045261, 0.0019397, -0.012117, -0.0027556, 0.00035252, 0.00062107, 8.8429e-05, 5.1196e-05),
    13: (2.6783, -0.66633, 0.17688, 0.010424, 0.0013083, 0.0047304, -0.0028904, -0.00031348, 0.00045191, 4.0412e-05),
    14: (-3.57, -1.8853, 0.22057, -0.057288, 0.03565, -0.0085551, 0.00048049, -0.0012206, 0.00038937, -0.00014859),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.4573, 0.6442, 1.55),  # 1
    (7.343, 0.077, None),
    (26.5, 0.2219, 1.67),
    (35.0, 0.025, None),
    (1.972, 0.2022, 1.66),  # 5
    (1.6283, 0.5738, None),
    (-16.3306, 0.4897, 1.55),
    (-5.0165, 0.0557, None),
    (2.6316, 0.2598, 1.67),
    (2.3188, 0.2705, None),  # 10
    (-12.9046, 0.9151, 1.55),
    (-1.8745, 0.8474, None),
    (-5.3161, 0.55, 1.55),
    (2.6399, 0.5478, None),
    (0.0, 0.11, 1.52),  # 15
    (0.0, 0.1835, None),  # 16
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
