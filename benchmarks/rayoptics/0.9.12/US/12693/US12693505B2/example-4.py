"""Wide-angle lens, 6 elements, 1.78 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.091  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (7.3207, 0.0061048, 0.0014745, -0.0009177, 0.0001591, -9.6369e-06, 0.0, 0.0, 0.0, 0.0),
    2: (-0.76382, 0.044613, 0.030059, -0.021441, 0.038491, -0.022546, 0.0, 0.0, 0.0, 0.0),
    3: (200.0, -0.14412, 0.35584, -2.9089, 13.168, -36.97, 64.517, -67.672, 39.036, -9.51),
    4: (29.642, -0.080654, 0.037323, 0.90296, -11.212, 71.757, -247.34, 478.26, -488.65, 205.94),
    6: (-16.463, 0.063428, -1.1195, 11.578, -79.329, 347.74, -963.73, 1630.4, -1533.4, 613.51),
    7: (0.84706, -0.028076, -0.30577, -0.7873, 8.2933, -31.42, 70.217, -94.784, 71.153, -22.732),
    8: (-127.33, 0.20802, -1.5875, 5.1217, -15.035, 33.791, -52.099, 51.474, -29.168, 7.1713),
    9: (-12.252, 0.014268, 0.22516, -1.3433, 3.1659, -4.4085, 3.9914, -2.3763, 0.87027, -0.15083),
    10: (-8.8747, -0.24215, 0.85653, -1.843, 2.7461, -2.7974, 1.8931, -0.80936, 0.19755, -0.020989),
    11: (0.096637, -0.036981, -0.0056333, -0.068764, 0.29904, -0.51335, 0.49362, -0.27119, 0.079618, -0.0096625),
    12: (-30.556, -0.27245, 0.13038, -0.14043, 0.17357, -0.16311, 0.10899, -0.045046, 0.0099951, -0.00090192),
    13: (-45.105, -0.073735, -0.010241, 0.042896, -0.038898, 0.020849, -0.0069917, 0.001436, -0.00016584, 8.248e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.705, 0.503, 1.81),  # 1
    (1.364, 0.962, None),
    (284.87, 0.941, 1.64),
    (-6.345, 0.097, None),
    (0.0, 0.069, None),  # 5
    (3.284, 0.653, 1.54),
    (-2.17, 0.144, None),
    (3.353, 0.333, 1.68),
    (1.36, 0.088, None),
    (1.62, 1.074, 1.54),  # 10
    (-2.716, 0.735, None),
    (-3.042, 0.45, 1.66),
    (5.107, 0.236, None),
    (0.0, 0.3, 1.52),
    (0.0, 0.4, None),  # 15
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
