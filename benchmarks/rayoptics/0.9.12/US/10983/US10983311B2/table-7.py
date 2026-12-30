"""Miniature camera lens, 7 elements, 4.05 mm, f/1.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.2  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.1175, -0.0156, 0.024204, -0.09781, 0.17337, -0.19047, 0.12789, -0.04982, 0.01023, -0.00087),
    2: (0.6677, 0.022425, -0.09945, -0.03482, 0.31896, -0.45624, 0.34105, -0.13723, 0.02472, -0.00102),
    3: (0.3965, 0.047508, -0.02565, -0.34066, 1.1255, -1.8089, 1.797, -1.1089, 0.3913, -0.06101),
    4: (-9.4105, -0.03504, 0.15824, -0.59821, 1.1752, -1.2413, 0.59335, 0.071448, -0.19452, 0.056103),
    5: (-6.007, -0.10012, 0.22738, -0.67194, 1.3129, -1.268, 0.28968, 0.54875, -0.49521, 0.12712),
    6: (-0.4009, -0.06473, 0.007186, 0.39193, -1.7036, 4.3526, -6.6688, 6.059, -3.0036, 0.62579),
    7: (-99.0, -0.04603, 0.08862, -0.65948, 2.2567, -4.9854, 6.9582, -5.9087, 2.7838, -0.55476),
    8: (19.2045, -0.09576, -0.00068, 0.11763, -0.40541, 0.5986, -0.67621, 0.61713, -0.33734, 0.075781),
    9: (-16.5271, -0.20066, 0.14271, -0.29744, 0.79082, -1.3885, 1.2395, -0.47271, 0.016108, 0.022047),
    10: (61.0232, -0.17842, 0.13003, -0.33222, 0.79828, -1.1524, 0.96957, -0.46792, 0.12027, -0.01277),
    11: (99.0, -0.03396, -0.02274, -0.10991, 0.24536, -0.23619, 0.1242, -0.03637, 0.005562, -0.00035),
    12: (-6.1719, -0.04225, -0.00535, -0.03253, 0.048458, -0.02151, 0.003683, -8.4e-06, -6.9e-05, 5.94e-06),
    13: (-1.6805, -0.11522, -0.0265, 0.06532, -0.02809, 0.005702, -0.00056, 1.22e-05, 2.08e-06, -1.3e-07),
    14: (-10.2674, -0.13346, 0.085292, -0.04604, 0.019216, -0.00592, 0.001258, -0.00017, 1.35e-05, -4.6e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.8838, 0.4547, 1.55),  # 1
    (2.9165, 0.03, None),
    (2.5316, 0.5825, 1.55),
    (11.5139, 0.0017, None),
    (3.1552, 0.22, 1.67),  # 5
    (2.0045, 0.3224, None),
    (42.2172, 0.4338, 1.55),
    (-64.8915, 0.1217, None),
    (14.7105, 0.3, 1.67),
    (11.9311, 0.2852, None),  # 10
    (-155.545, 0.6824, 1.55),
    (-1.2991, 0.2569, None),
    (-3.4501, 0.3, 1.54),
    (1.5264, 0.3144, None),
    (0.0, 0.21, 1.52),  # 15
    (0.0, 0.5004, None),  # 16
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
