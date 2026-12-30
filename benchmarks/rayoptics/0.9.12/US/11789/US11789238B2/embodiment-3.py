"""Miniature camera lens, 7 elements, 5.35 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.9079, 0.018835, -0.0067617, 0.041328, -0.11066, 0.17959, -0.17967, 0.10719, -0.034964, 0.004743),
    2: (8.1954, -0.018584, 0.075922, -0.12052, 0.19402, -0.30806, 0.36702, -0.27206, 0.10776, -0.017272),
    3: (8.9539, -0.032669, 0.11867, -0.14474, 0.11632, -0.089686, 0.12734, -0.1431, 0.076914, -0.015153),
    4: (0.8593, -0.030886, 0.11365, -0.2807, 0.87269, -2.0019, 3.054, -2.7666, 1.3189, -0.25367),
    5: (7.3771, -0.0049099, 0.096632, -0.31254, 1.2123, -2.7438, 3.9843, -3.4607, 1.6113, -0.30785),
    6: (25.0, -0.0085866, -0.0062319, 0.20396, -0.62898, 1.379, -1.902, 1.6612, -0.8314, 0.1853),
    7: (25.0, -0.11112, -0.0087982, -0.0031786, 0.1349, -0.40397, 0.55412, -0.33997, 0.046097, 0.024862),
    8: (-6.6699, -0.090678, -0.093694, 0.37555, -1.1205, 2.1453, -2.6293, 1.9935, -0.85083, 0.1565),
    9: (-87.8536, -0.085062, -0.14915, 0.50469, -1.2998, 2.1157, -2.2676, 1.5197, -0.5773, 0.095399),
    10: (-64.7339, -0.088232, -0.018564, 0.039334, -0.0079994, -0.081871, 0.12907, -0.09344, 0.034516, -0.0051021),
    11: (-34.5685, -0.089608, -0.056749, -0.025995, 0.18732, -0.29151, 0.24834, -0.12262, 0.032279, -0.0034547),
    12: (1.6108, 0.0058891, -0.10585, 0.12123, -0.096358, 0.057342, -0.022556, 0.0053626, -0.00069584, 3.7787e-05),
    13: (-8.2042, -0.07173, 0.023332, -0.0026061, 0.00021195, -9.1134e-05, 2.3442e-05, -2.7785e-06, 1.5982e-07, -3.6607e-09),
    14: (-23.0835, -0.055129, 0.022645, -0.0075932, 0.0019155, -0.00035703, 4.6379e-05, -3.8555e-06, 1.8058e-07, -3.5745e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7341, 0.7576, 1.547),  # 1
    (11.969, 0.0622, None),
    (14.2307, 0.24, 1.668),
    (3.8509, 0.1379, None),
    (9.542, 0.3687, 1.547),  # 5
    (-300.0, 0.2148, None),
    (-359.5294, 0.3205, 1.646),
    (58.0123, 0.3326, None),
    (-5.8794, 0.2637, 1.668),
    (-4.9514, 0.4645, None),  # 10
    (-4.789, 0.3888, 1.547),
    (-4.0932, 0.6565, None),
    (-6.1442, 0.5575, 1.537),
    (3.8132, 0.3047, None),
    (0.0, 0.11, 1.517),  # 15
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
