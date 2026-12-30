"""Miniature camera lens, 7 elements, 4.784 mm, f/1.58. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.24  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    1: (-3.6056, 0.0006, 0.0002, -0.0091, 0.0008, 0.0037, -0.0023, 0.0006, -6e-05),
    2: (-9.0241, -0.0381, -0.0034, 0.0057, 0.0064, -0.0066, 0.0021, -0.0002, 0.0),
    3: (-2.5303, -0.0646, 0.0638, -0.0489, 0.0502, -0.0297, 0.0079, -0.0003, -0.0002),
    4: (-90.0, -0.061, 0.1445, -0.2496, 0.2927, -0.227, 0.1117, -0.0313, 0.0037),
    5: (0.0, -0.0873, 0.1992, -0.3055, 0.3359, -0.2538, 0.1258, -0.0363, 0.0045),
    6: (4.7161, -0.0546, 0.0965, -0.1239, 0.0985, -0.0415, 0.0003, 0.0073, -0.0021),
    7: (0.0, -0.0683, 0.0579, -0.1095, 0.1139, -0.0757, 0.0284, -0.0061, 0.0009),
    8: (0.0, -0.1131, 0.1074, -0.1248, 0.0808, -0.0284, 0.0031, 0.0006, -1e-05),
    9: (-17.253, -0.0425, -0.0026, 0.0281, -0.0272, 0.0102, -0.0011, -0.0003, 7e-05),
    10: (-15.241, -0.0436, -0.0118, 0.0343, -0.0279, 0.0119, -0.0029, 0.0004, -2e-05),
    11: (0.0, 0.0034, -0.0267, 0.0138, -0.0061, 0.0018, -0.0003, 2e-05, -8e-07),
    12: (-1.2097, 0.0895, -0.0603, 0.0269, -0.0083, 0.0018, -0.0003, 2e-05, -7e-07),
    13: (-4.5375, -0.0806, 0.0002, 0.0144, -0.005, 0.0008, -8e-05, 4e-06, -8e-08),
    14: (-9.2133, -0.0675, 0.0218, -0.005, 0.0008, -0.0001, 8e-06, -4e-07, 7e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.368882, 0.367771, 1.546),  # 1
    (2.149833, 0.055693, None),
    (1.901715, 0.8054, 1.546),
    (34.69271, 0.055693, None),
    (8.116881, 0.245048, 1.679),  # 5
    (3.249705, 0.44958, None),
    (27.77257, 0.345117, 1.646),
    (15.68604, 0.292205, None),
    (2.481018, 0.30074, 1.646),
    (2.530918, 0.421042, None),  # 10
    (8.852122, 0.594719, 1.546),
    (-2.33268, 0.433709, None),
    (-5.6504, 0.400987, 1.546),
    (2.11, 0.196308, None),
    (0.0, 0.11, 1.5187),  # 15
    (0.0, 0.713029, None),  # 16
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
