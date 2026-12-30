"""Miniature camera lens, 8 elements, 5.126 mm, f/1.553. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0636, 0.0197, -0.0275, 0.0526, -0.0617, 0.0469, -0.023, 0.007, -0.0012, 0.0001),
    2: (5.7362, -0.0344, 0.068, -0.1062, 0.095, -0.0483, 0.0118, -0.0001, -0.0005, 0.0001),
    3: (-4.7433, -0.0521, 0.1005, -0.193, 0.2614, -0.23, 0.1313, -0.0469, 0.0095, -0.0008),
    4: (-6.5299, -0.0138, -0.0311, 0.1552, -0.3169, 0.3807, -0.2792, 0.1236, -0.0304, 0.0032),
    5: (-9.9944, -0.0353, 0.1039, -0.359, 0.6415, -0.7112, 0.49, -0.2036, 0.0467, -0.0045),
    6: (-8.1202, -0.0303, -0.0065, 0.0085, -0.0175, 0.0083, -0.0006, -0.0002, -0.0001, 0.0),
    7: (8.1818, -0.1384, 0.1951, -0.4447, 0.6468, -0.597, 0.3448, -0.1202, 0.0231, -0.0019),
    8: (-16.7481, -0.1042, 0.1036, -0.1904, 0.23, -0.1763, 0.0857, -0.0254, 0.0042, -0.0003),
    9: (-27.6061, -0.0269, 0.0604, -0.0932, 0.0701, -0.0314, 0.0092, -0.0018, 0.0002, 0.0),
    10: (-1.2752, 0.0694, -0.0641, 0.0286, -0.0094, 0.0031, -0.0008, 0.0001, 0.0, 0.0),
    11: (-3.6588, 0.0558, -0.0799, 0.0493, -0.0202, 0.0052, -0.0008, 0.0001, 0.0, 0.0),
    12: (8.2769, -0.0069, 0.011, -0.0064, 0.0016, -0.0002, 0.0, 0.0, 0.0, 0.0),
    13: (-4.671, 0.0496, -0.0469, 0.0178, -0.0037, 0.0004, 0.0, 0.0, 0.0, 0.0),
    14: (-46.5147, 0.1094, -0.108, 0.049, -0.0125, 0.0019, -0.0002, 0.0, 0.0, 0.0),
    15: (-99.0, -0.0704, -0.0077, 0.0224, -0.0085, 0.0016, -0.0002, 0.0, 0.0, 0.0),
    16: (-1.3258, -0.1343, 0.0524, -0.0128, 0.002, -0.0002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.313, 0.922, 1.546),  # 1
    (11.436, 0.205, None),
    (17.537, 0.261, 1.677),
    (5.126, 0.3, None),
    (6.766, 0.506, 1.546),  # 5
    (14.057, 0.294, None),
    (9.529, 0.341, 1.677),
    (8.458, 0.408, None),
    (-7.543, 0.585, 1.546),
    (-2.152, 0.067, None),  # 10
    (55.842, 0.386, 1.546),
    (-12.379, 0.06, None),
    (-8.66, 0.432, 1.546),
    (-9.67, 0.368, None),
    (-7.724, 0.317, 1.546),  # 15
    (2.292, 0.188, None),
    (0.0, 0.21, 1.518),
    (0.0, 0.646, None),  # 18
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
