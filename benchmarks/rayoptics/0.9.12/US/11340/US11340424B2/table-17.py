"""Miniature camera lens, 8 elements, 5.102 mm, f/1.546. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.25  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-1.0622, 0.0178, -0.0128, 0.0076, 0.01, -0.0198, 0.0144, -0.0055, 0.0011, -0.0001),
    2: (5.6036, -0.0363, 0.0809, -0.1406, 0.1463, -0.0947, 0.0379, -0.0089, 0.0011, -0.0001),
    3: (-4.7433, -0.0542, 0.1147, -0.2402, 0.345, -0.3169, 0.1866, -0.068, 0.014, -0.0012),
    4: (-6.5766, -0.0084, -0.057, 0.2177, -0.4092, 0.4647, -0.3247, 0.1372, -0.0322, 0.0032),
    5: (-9.7993, -0.0432, 0.1425, -0.4371, 0.728, -0.7662, 0.5092, -0.2065, 0.0466, -0.0045),
    6: (-8.1202, -0.037, 0.0257, -0.0664, 0.0888, -0.0872, 0.0531, -0.0183, 0.0033, -0.0002),
    7: (8.0131, -0.131, 0.1547, -0.3453, 0.5063, -0.4744, 0.2772, -0.0972, 0.0187, -0.0015),
    8: (-16.4648, -0.1035, 0.0974, -0.1744, 0.2085, -0.1592, 0.0775, -0.0231, 0.0038, -0.0003),
    9: (-27.606, -0.0275, 0.0645, -0.1014, 0.0782, -0.0359, 0.0106, -0.0021, 0.0002, 0.0),
    10: (-1.2775, 0.071, -0.0663, 0.0301, -0.0099, 0.0032, -0.0008, 0.0001, 0.0, 0.0),
    11: (-3.6588, 0.0555, -0.0795, 0.0492, -0.0202, 0.0052, -0.0008, 0.0001, 0.0, 0.0),
    12: (7.8127, -0.0068, 0.0108, -0.0063, 0.0016, -0.0002, 0.0, 0.0, 0.0, 0.0),
    13: (-4.2234, 0.0503, -0.0474, 0.018, -0.0037, 0.0005, 0.0, 0.0, 0.0, 0.0),
    14: (-47.1881, 0.1086, -0.1068, 0.0483, -0.0123, 0.0019, -0.0002, 0.0, 0.0, 0.0),
    15: (-99.0, -0.0713, -0.0073, 0.0223, -0.0085, 0.0016, -0.0002, 0.0, 0.0, 0.0),
    16: (-1.3383, -0.1348, 0.0526, -0.0128, 0.002, -0.0002, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.312, 0.933, 1.546),  # 1
    (11.561, 0.222, None),
    (17.928, 0.262, 1.677),
    (5.041, 0.275, None),
    (6.567, 0.519, 1.546),  # 5
    (13.507, 0.264, None),
    (9.35, 0.345, 1.677),
    (8.498, 0.408, None),
    (-7.54, 0.596, 1.546),
    (-2.156, 0.063, None),  # 10
    (52.11, 0.394, 1.546),
    (-13.297, 0.061, None),
    (-9.192, 0.436, 1.546),
    (-9.849, 0.369, None),
    (-7.827, 0.31, 1.546),  # 15
    (2.296, 0.184, None),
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
