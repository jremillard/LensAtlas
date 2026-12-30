"""Miniature camera lens, 7 elements, 3.894 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-17.203, -0.082054, -0.0016843, 0.031501, -0.026639, -0.0015262, 0.0033349, 0.0046722),
    2: (-5.3287, -0.087441, -0.027511, 0.028533, 0.0050101, -0.0044482, -0.00043932, 0.0016984),
    3: (0.14239, -0.13953, 0.051183, -0.0012649, -0.0061027, 0.0098128, -0.0012219, -0.0030501),
    4: (7.4544, -0.058145, 0.052483, -0.0091589, -0.0006841, -0.011987, -0.0025496, 0.00072502),
    5: (-1.3311, -0.033392, -0.0050549, 0.0043138, -0.0032594, -0.0041123, -0.0017975, -0.0016435),
    6: (0.0, -0.053557, 0.024224, -0.0064189, 0.00087761, -0.00050939, -0.0010559, 0.0003256),
    7: (0.10452, -0.12079, 0.023944, -0.0096912, 0.0089945, -0.0022393, -9.2523e-05, -0.00040369),
    8: (-0.076288, -0.094994, 0.0046625, 0.0011059, 0.0020811, -6.5403e-05, -0.00050547, -0.00020808),
    9: (5.2836, 0.012332, 0.021468, -0.0057274, -0.00036076, 0.00011308, 7.822e-05, -8.5675e-06),
    10: (-3.8011, -0.043792, 0.033639, -0.0040928, -0.00061825, 1.0613e-05, -2.228e-06, 8.4122e-06),
    11: (8.9658, -0.020632, 0.0021032, 0.00016841, 1.3342e-05, -3.1697e-05, 3.8118e-06, -7.291e-08),
    12: (0.39849, -0.015313, -0.0032642, 6.8422e-05, -9.6724e-06, 4.4725e-06, -1.0779e-06, 3.9556e-08),
    13: (-9.9828, -0.037068, -0.00050559, 0.00029626, 3.3645e-06, -3.0626e-06, 1.7629e-07, 5.3882e-08),
    14: (-4.375, -0.038209, 0.0053306, -0.00032739, 6.7824e-07, 8.451e-07, -5.851e-09, -7.1508e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.672, 0.24, 1.6355),  # 1
    (1.336, 0.04, None),
    (1.794, 0.617, 1.5352),
    (11.232, 0.1, None),
    (6.555, 0.329, 1.7725),  # 5
    (-54.176, 0.267, None),
    (2.128, 0.252, 2.0018),
    (2.21, 1.151, None),
    (-3.948, 0.575, 1.5346),
    (-1.222, 0.03, None),  # 10
    (14.56, 0.568, 1.5346),
    (7.418, 0.03, None),
    (2.848, 0.3, 1.6613),
    (1.137, 0.542, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.5, None),  # 16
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
