"""Miniature camera lens, 7 elements, 4.3329 mm, f/1.498. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-3.7488, 0.0012, -0.0066, -0.0004, -0.0198, 0.0252, -0.0132, 0.0034, -0.0004),
    2: (-7.1577, -0.061, -0.0104, 0.0163, 0.0115, -0.0163, 0.0063, -0.0009, 0.0),
    3: (-2.6408, -0.0742, 0.0698, -0.0582, 0.0727, -0.0412, 0.0034, 0.0048, -0.0013),
    4: (-99.0, -0.0752, 0.197, -0.3925, 0.5174, -0.4377, 0.2286, -0.0663, 0.008),
    5: (0.0, -0.1076, 0.2644, -0.4642, 0.6109, -0.5485, 0.3128, -0.0997, 0.0134),
    6: (4.364, -0.0584, 0.0882, -0.068, -0.0405, 0.1629, -0.1817, 0.0962, -0.0201),
    7: (0.0, -0.0603, 0.0743, -0.2389, 0.4197, -0.4882, 0.353, -0.1472, 0.0274),
    8: (0.0, -0.1174, 0.165, -0.2983, 0.348, -0.2864, 0.1556, -0.0507, 0.0077),
    9: (-15.429, -0.0562, 0.0005, 0.0397, -0.0576, 0.0355, -0.0117, 0.0015, 3e-05),
    10: (-9.1654, -0.1003, 0.0623, -0.0379, 0.0141, -0.0032, 5e-05, 0.0002, -3e-05),
    11: (0.0, -0.001, -0.0216, 0.0157, -0.0111, 0.0043, -0.0009, 8e-05, -3e-06),
    12: (-1.7327, 0.1074, -0.0935, 0.0649, -0.0289, 0.0078, -0.0012, 0.0001, -4e-06),
    13: (0.6082, -0.1509, 0.0462, 0.0036, -0.0043, 0.001, -0.0001, 6e-06, -2e-07),
    14: (-8.5925, -0.0951, 0.041, -0.0124, 0.0026, -0.0004, 4e-05, -2e-06, 4e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.1873, 0.3243, 1.546),  # 1
    (1.8391, 0.0497, None),
    (1.6361, 0.774, 1.546),
    (30.6063, 0.03, None),
    (7.2628, 0.21, 1.678),  # 5
    (2.9652, 0.4149, None),
    (14.3312, 0.3269, 1.645),
    (12.1292, 0.2502, None),
    (2.1804, 0.25, 1.645),
    (2.1733, 0.3831, None),  # 10
    (8.6678, 0.661, 1.546),
    (-1.9375, 0.311, None),
    (-7.6533, 0.365, 1.546),
    (1.6261, 0.22, None),
    (0.0, 0.11, 1.518),  # 15
    (0.0, 0.6351, None),  # 16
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
