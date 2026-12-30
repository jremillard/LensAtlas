"""Microscope built into a smartphone, 2x, embodiment 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.064  # no value depends on it
DISTANCE = 0.224  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (0.204, 0.53, -0.319, -0.0968, 0.23, -0.119, 0.0264, -0.00219),
    4: (-12.5, 0.603, -0.23, -0.558, 0.637, -0.286, 0.061, -0.00507),
    5: (-6.66, -0.221, 1.27, -2.13, 2.03, -1.13, 0.337, -0.0418),
    6: (-7.07, -0.204, 1.11, -1.8, 1.67, -0.759, 0.127, 0.0009),
    7: (-0.826, -0.368, 1.96, -6.79, 12.0, -12.3, 6.67, -1.43),
    8: (-5.26, 0.168, 1.02, -3.52, -2.01, 15.2, -17.0, 6.04),
    9: (-0.883, 0.415, -1.15, 6.46, -22.2, 30.9, -14.9, 0.0),
    10: (-34.3, 0.464, -1.67, 8.39, -26.7, 38.2, -19.8, 0.0),
    11: (-67.4, 0.272, -0.905, 8.0, -29.2, 47.8, -32.3, 0.0),
    12: (-99.0, 0.345, -0.647, 9.97, -39.2, 78.8, -63.7, 0.0),
    13: (-5.82, 0.15, -1.11, 4.32, -12.8, 23.1, -16.6, 0.0),
    14: (-5.91, 0.803, -3.81, 11.9, -26.1, 32.7, -19.9, 0.0),
    15: (58.2, 0.34, -2.11, 7.57, -14.5, 14.8, -5.86, 0.0),
    16: (-0.305, -0.00483, -0.203, 1.24, -3.13, 4.64, -1.81, 0.0),
    18: (0.0861, -0.00369, -0.00114, -0.00292, 0.000664, 0.000353, -0.000712, 0.0),
    19: (-30.0, 0.00447, 0.00594, -0.00209, -0.00874, -0.00498, 0.00691, 0.0),
    20: (-30.0, 0.00827, 0.0419, -0.0266, -0.0069, 0.00956, 7.35e-05, 0.0),
    21: (-2.3, 0.0227, 0.0544, -0.0329, 0.0242, -0.00122, 0.000294, 0.0),
    22: (8.25, -0.0432, -0.00403, 0.0157, -0.00375, -0.00888, 0.00763, 0.0),
    23: (2.99, -0.0226, 0.00304, 0.00219, -0.000268, -0.000146, 0.000106, 0.0),
    24: (0.307, -0.00854, 0.00267, -0.000687, 4.38e-05, 8.97e-05, 2.9e-07, 0.0),
    25: (-3.57, -0.0359, 0.0103, -0.00205, 0.000362, -3.27e-06, -7.47e-07, 0.0),
    26: (-2.03, -0.0354, 0.0094, -0.000407, -0.000145, 2.68e-05, -1.43e-06, 0.0),
    27: (-21.4, -0.0292, 0.00493, -0.000684, 6.24e-05, -4.4e-06, 1.88e-07, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.105, 1.52),  # 1
    (0.0, 0.15, None),
    (-3.0211, 0.19, 1.51),
    (2.3585, 0.525, None),
    (-1.6502, 0.249, 1.54),  # 5
    (-0.78125, 0.02, None),
    (0.92593, 0.185, 1.61),
    (0.60976, 0.202, None),
    (2.4752, 0.303, 1.54),
    (-8.0645, 0.119, None),  # 10
    (-4.2918, 0.116, 1.67),
    (-9.3458, 0.233, None),
    (-1.0977, 0.115, 1.61),
    (-1.9194, 0.02, None),
    (-44.444, 0.392, 1.54),  # 15
    (-1.1521, 0.224, None),
    (0.0, 0.5, None),
    (1.8692, 0.99, 1.54),
    (-12.87, 0.1, None),
    (-77.519, 0.3, 1.63),  # 20
    (3.1348, 0.52, None),
    (-7.8125, 0.49, 1.63),
    (-5.3763, 0.45, None),
    (-3.7313, 0.89, 1.54),
    (-1.7271, 0.67, None),  # 25
    (-3.7453, 0.5, 1.54),
    (3.3557, 0.6, None),
    (0.0, 0.15, 1.52),
    (0.0, 0.277, None),  # 29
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
