"""Microscope built into a smartphone, 4x, embodiment 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.043  # no value depends on it
DISTANCE = 0.0415  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-4.76, 1.92, -4.78, 8.64, -5.63, -3.37, 3.69, 0.0),
    4: (-20.0, 2.78, -6.49, 5.8, -1.92, 0.0, 0.0, 0.0),
    5: (-1.0, -1.88, 7.26, -9.36, 3.99, 0.782, 0.0, 0.0),
    6: (-1.99, 0.107, 1.69, 2.18, -0.197, -6.97, 0.0, 0.0),
    7: (3.1, 1.67, -5.58, 20.0, -31.2, 0.0, 0.0, 0.0),
    8: (-1.0, 1.55, -2.85, 51.3, -240.0, 16.2, 5900.0, -24100.0),
    9: (-4.45, 0.127, -19.1, 91.5, -351.0, 0.0, 0.0, 0.0),
    10: (-20.0, 2.29, -23.3, 120.0, -177.0, 0.0, 0.0, 0.0),
    11: (-1.0, 0.628, -12.7, 94.3, -525.0, 0.0, 0.0, 0.0),
    12: (0.034, -0.161, -2.37, 18.5, 263.0, -26.1, 0.0, 0.0),
    14: (0.0861, -0.00369, -0.00114, -0.00292, 0.000664, 0.000353, -0.000712, 0.0),
    15: (-30.0, 0.00447, 0.00594, -0.00209, -0.00874, -0.00498, 0.00691, 0.0),
    16: (-30.0, 0.00827, 0.0419, -0.0266, -0.0069, 0.00956, 7.35e-05, 0.0),
    17: (-2.3, 0.0227, 0.0544, -0.0329, 0.0242, -0.00122, 0.000294, 0.0),
    18: (8.25, -0.0432, -0.00403, 0.0157, -0.00375, -0.00888, 0.00763, 0.0),
    19: (2.99, -0.0226, 0.00304, 0.00219, -0.000268, -0.000146, 0.000106, 0.0),
    20: (0.307, -0.00854, 0.00267, -0.000687, 4.38e-05, 8.97e-05, 2.9e-07, 0.0),
    21: (-3.57, -0.0359, 0.0103, -0.00205, 0.000362, -3.27e-06, -7.47e-07, 0.0),
    22: (-2.03, -0.0354, 0.0094, -0.000407, -0.000145, 2.68e-05, -1.43e-06, 0.0),
    23: (-21.4, -0.0292, 0.00493, -0.000684, 6.24e-05, -4.4e-06, 1.88e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.075, 1.52),  # 1
    (0.0, 0.25, None),
    (-0.37453, 0.138, 1.54),
    (-0.80645, 0.111, None),
    (-25.0, 0.138, 1.54),  # 5
    (-1.5649, 0.225, None),
    (1.1521, 0.335, 1.54),
    (3.3557, 0.227, None),
    (-0.67114, 0.108, 1.63),
    (-1.8416, 0.058, None),  # 10
    (-12.5, 0.161, 1.54),
    (-0.59524, 0.0235, None),
    (0.0, 0.241, None),
    (1.8692, 0.99, 1.54),
    (-12.87, 0.03, None),  # 15
    (-77.519, 0.3, 1.63),
    (3.1348, 0.52, None),
    (-7.8125, 0.49, 1.63),
    (-5.3763, 0.45, None),
    (-3.7313, 0.89, 1.54),  # 20
    (-1.7271, 0.67, None),
    (-3.7453, 0.5, 1.54),
    (3.3557, 0.6, None),
    (0.0, 0.15, 1.52),
    (0.0, 0.575, None),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
