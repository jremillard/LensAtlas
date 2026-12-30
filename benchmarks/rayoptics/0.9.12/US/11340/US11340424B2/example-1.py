"""Miniature camera lens, 8 elements, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.048, 0.0221, 0.0111, -0.0338, 0.0934, -0.1598, 0.1654, -0.1021, 0.034, -0.0048),
    2: (-0.8852, -0.0418, 0.0586, -0.2214, 0.5998, -1.043, 1.1258, -0.7342, 0.2649, -0.0406),
    3: (-3.9564, -0.0963, 0.1879, -0.5654, 1.6233, -3.0298, 3.5408, -2.5024, 0.9796, -0.163),
    4: (-4.8667, -0.0683, 0.1256, -0.2315, 0.5981, -1.1574, 1.4929, -1.1835, 0.5215, -0.096),
    5: (-6.0535, -0.0537, 0.0641, -0.3843, 1.076, -2.0031, 2.3634, -1.6902, 0.6673, -0.1104),
    6: (-1.0507, -0.1016, 0.0933, -0.223, 0.3347, -0.4324, 0.3856, -0.2085, 0.0649, -0.0098),
    7: (4.6044, -0.2324, 0.1982, -0.6013, 1.382, -2.0781, 1.9419, -1.0915, 0.3428, -0.0471),
    8: (-8.7421, -0.1572, 0.0982, -0.2661, 0.5435, -0.6878, 0.5413, -0.2572, 0.0673, -0.0074),
    9: (-27.3339, -0.0147, 0.0237, -0.0936, 0.1181, -0.089, 0.0466, -0.0175, 0.004, -0.0004),
    10: (-1.3994, 0.1191, -0.1718, 0.1368, -0.0764, 0.0328, -0.0096, 0.0017, -0.0002, 0.0),
    11: (-2.3975, 0.0534, -0.1241, 0.0939, -0.0632, 0.0302, -0.0086, 0.0014, -0.0001, 0.0),
    12: (-0.2466, -0.0316, 0.0469, -0.0312, 0.0109, -0.0022, 0.0002, 0.0, 0.0, 0.0),
    13: (-13.5145, 0.0262, -0.0386, 0.0262, -0.0103, 0.0024, -0.0003, 0.0, 0.0, 0.0),
    14: (-50.6951, 0.1183, -0.1302, 0.0693, -0.02, 0.0028, -0.0001, 0.0, 0.0, 0.0),
    15: (-98.5085, -0.0783, -0.0178, 0.0631, -0.0361, 0.0102, -0.0017, 0.0002, 0.0, 0.0),
    16: (-1.1776, -0.2027, 0.104, -0.0371, 0.0092, -0.0016, 0.0002, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.795, 0.706, 1.546),  # 1
    (7.026, 0.154, None),
    (14.528, 0.23, 1.677),
    (4.643, 0.237, None),
    (6.269, 0.415, 1.546),  # 5
    (9.993, 0.162, None),
    (5.018, 0.26, 1.677),
    (5.109, 0.337, None),
    (-7.227, 0.774, 1.546),
    (-1.587, 0.025, None),  # 10
    (-12.159, 0.25, 1.546),
    (-10.214, 0.027, None),
    (-8.129, 0.4, 1.546),
    (-9.179, 0.233, None),
    (-6.692, 0.23, 1.546),  # 15
    (1.929, 0.171, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.64, None),  # 18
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
out["f"] = focal_length(lens)
print(json.dumps(out))
