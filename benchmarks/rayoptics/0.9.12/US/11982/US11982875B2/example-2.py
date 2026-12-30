"""Wide-angle lens, 7 elements, 2.23 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-41.602, 0.091714, -0.036591, 0.01353, -0.0035917, 0.00061965, -6.4047e-05, 3.1276e-06, 0.0, 0.0),
    2: (0.0, 0.27847, -0.12746, 0.15577, -0.11191, 0.072796, -0.026404, 0.0, 0.0, 0.0),
    3: (0.0, 0.033553, -0.051279, -0.012119, -0.0031839, 0.0063611, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.1013, -0.11308, 0.098945, -0.14254, 0.10209, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, 0.088034, -0.020684, -0.21534, 0.56908, -0.91222, 0.56936, 0.0, 0.0, 0.0),
    7: (-2.3364, -0.00081433, -0.081166, 0.16749, -0.32841, 0.30853, -0.16783, 0.0, 0.0, 0.0),
    9: (0.0, -0.12045, 0.14277, -0.37535, 0.69006, -0.91032, 0.67653, -0.23469, 0.0, 0.0),
    10: (0.0, -0.15869, 0.14451, -0.12474, 0.025493, 0.086597, -0.108, 0.051005, -0.0088127, 0.0),
    11: (0.0, 0.028736, -0.041899, 0.04356, -0.023615, -0.021204, 0.035833, -0.016528, 0.0024948, 0.0),
    12: (-1.0, 0.18269, -0.46379, 0.61344, -0.55563, 0.35131, -0.14912, 0.037307, -0.0039998, 0.0),
    13: (-1.0, 0.13144, -0.35245, 0.45626, -0.50566, 0.38645, -0.18977, 0.056648, -0.009129, 0.00059164),
    14: (0.0, 0.05395, 0.071191, -0.13757, 0.089515, -0.030768, 0.0060422, -0.00065964, 3.4824e-05, -5.6161e-07),
    15: (0.0, -0.27888, 0.11411, 0.055414, -0.099669, 0.055829, -0.016554, 0.0027735, -0.00024809, 9.2201e-06),
    16: (-1.0, -0.41194, 0.28531, -0.14615, 0.052224, -0.01298, 0.0021958, -0.00023991, 1.5145e-05, -4.1585e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.852, 0.704, 1.545),  # 1
    (6.629, 0.618, None),
    (31.088, 0.48, 1.669),
    (19.311, 0.304, None),
    (0.0, -0.065, None),  # 5
    (3.24, 0.796, 1.544),
    (-1.664, 0.064, None),
    (0.0, 0.077, None),
    (3.915, 0.32, 1.669),
    (2.162, 0.329, None),  # 10
    (147.275, 0.96, 1.544),
    (-1.844, 0.02, None),
    (-18.623, 0.52, 1.639),
    (-9.465, 0.304, None),
    (2.619, 0.32, 1.669),  # 15
    (1.113, 0.5, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.382, None),  # 18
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
