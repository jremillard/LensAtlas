"""Miniature camera lens, 6 elements, 4.3 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.612, -0.0081, -0.0099, 0.0073, -0.095, 0.2674, -0.3954, 0.2336, 0.0151, -0.046),
    2: (-4.1625, -0.0391, -0.2367, 0.9589, -4.0309, 10.1767, -15.2267, 14.088, -7.3681, 1.5993),
    3: (-9.8056, -0.0252, -0.2033, 0.6674, -2.0562, 3.3684, -1.5036, -1.8329, 2.4573, -0.9049),
    4: (0.0, 0.0009, -0.2438, 1.1521, -3.978, 9.4522, -14.4691, 13.4578, -6.8702, 1.4571),
    5: (45.1543, -0.031, -0.2286, 0.8932, -2.4757, 4.1254, -3.7518, 1.0546, 0.8811, -0.5756),
    6: (-10.4026, 0.0405, -0.0803, 0.3016, -0.8203, 1.4776, -1.7427, 1.3258, -0.5803, 0.1109),
    7: (0.0, -0.024, -0.0637, -0.0554, 0.6188, -1.3521, 1.5671, -1.0601, 0.3947, -0.0631),
    8: (0.0, 0.0152, -0.1666, 0.1601, 0.012, -0.1505, 0.152, -0.076, 0.0194, -0.002),
    9: (0.0, 0.1283, -0.1667, 0.0961, -0.046, 0.0144, 0.0001, -0.0021, 0.0007, -7.1717e-05),
    10: (0.0, -0.0845, 0.2435, -0.2985, 0.2003, -0.0852, 0.0235, -0.0041, 0.0004, -1.7995e-05),
    11: (-6.9269, -0.1468, 0.0715, -0.0137, -0.0083, 0.0057, -0.0014, 0.0002, -1.265e-05, 3.46e-07),
    12: (-3.7167, -0.1082, 0.0509, -0.0176, 0.0038, -0.0005, 5.9583e-05, -5.4885e-06, 3.4093e-07, -9.5697e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.7727, 0.4494, 1.546),  # 1
    (2.4448, 0.0489, None),
    (3.3097, 0.4598, 1.546),
    (-12.0902, 0.03, None),
    (6.8698, 0.24, 1.656),  # 5
    (2.8808, 0.4505, None),
    (-50.2925, 0.3202, 1.656),
    (-28.6158, 0.3697, None),
    (10.5233, 0.6031, 1.546),
    (6.9911, 0.2251, None),  # 10
    (1.5591, 0.7233, 1.546),
    (1.3219, 0.32, None),
    (0.0, 0.21, None),
    (0.0, 0.72, None),  # 14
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
