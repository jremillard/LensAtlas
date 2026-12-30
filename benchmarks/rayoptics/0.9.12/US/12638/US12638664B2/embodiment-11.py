"""Microscope built into a smartphone, 2x, embodiment 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.058  # no value depends on it
DISTANCE = 0.259  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-18.2, 0.257, -0.164, 0.101, 0.0058, -0.00948, -0.00527, 0.000153),
    4: (-3.71, 0.0209, -0.0475, -0.0157, -0.0192, 0.00539, 0.0146, -0.00615),
    5: (-25.8, -0.424, 1.32, -0.499, -0.727, 0.56, 0.0, 0.0),
    6: (-13.2, 0.784, -0.821, 2.36, -0.65, -1.83, 0.0, 0.0),
    7: (-1.8, 0.0903, -0.451, 0.917, 0.143, -0.964, 0.0, 0.0),
    8: (0.724, -1.8, 5.21, -10.9, 9.62, 6.39, -19.6, 0.0),
    9: (0.0, 0.331, 1.54, 0.407, -22.0, 39.4, -45.7, -0.0714),
    10: (0.0, 0.779, 0.925, -0.506, -20.0, 29.9, -1.3e-07, -3.21e-08),
    11: (0.0, 0.0826, 0.433, -2.21, 4.54, 15.2, 7.26e-08, -2.01e-08),
    12: (41.8, -0.483, 0.731, -2.99, 18.8, -57.3, 87.9, 0.265),
    13: (-3.68, -0.00686, -0.0547, -3.21, 12.7, -17.9, -2.59, 0.00192),
    14: (-13.4, 0.0762, 0.588, -2.71, 1.49, 6.5, -3.41, -0.0165),
    15: (0.0, -0.33, 0.507, 0.488, -2.25, -1.53, 10.6, 0.0),
    16: (-0.261, -0.026, 0.0163, 0.435, 0.61, -5.99, 10.3, 0.0),
    18: (0.187, -0.000619, 0.0284, -0.0501, -0.00341, 0.0996, -0.0775, 0.0),
    19: (5.0, -0.0455, 0.126, -0.108, -0.0112, 0.0429, -0.0365, 0.0),
    20: (-20.8, -0.0712, 0.127, -0.0361, -0.122, 0.0449, 0.0152, 0.0),
    21: (-5.06, 0.00254, 0.0421, 0.0949, -0.229, 0.153, -0.0243, 0.0),
    22: (0.0, -0.0705, -0.0428, 0.061, -0.0424, -4e-11, 0.0, 0.0),
    23: (0.0, -0.0785, -0.0109, -0.0265, 0.00143, -2.61e-10, 0.0, 0.0),
    24: (-40.0, -0.0972, -0.00561, 0.00668, -0.0366, -0.00814, 0.0916, -0.0485),
    25: (1.64, -0.044, -0.0177, 0.0272, 0.0365, -0.00358, -0.00659, 0.0),
    26: (-3.79, -0.0496, -0.0142, 0.121, -0.0528, -0.0106, 0.00482, 0.000401),
    27: (-0.817, 0.135, -0.0379, 0.0177, 0.00843, -0.0032, -0.00254, 0.000816),
    28: (-31.6, -0.128, 0.0701, -0.0419, 0.021, -0.0059, 0.000822, -4.49e-05),
    29: (-9.11, -0.0519, 0.0204, -0.00827, 0.00225, -0.000385, 3.66e-05, -1.43e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.15, 1.52),  # 1
    (0.0, 0.1, None),
    (-0.97, 0.25, 1.53),
    (1.38, 0.053, None),
    (1.14, 0.302, 1.53),  # 5
    (-1.64, 0.0125, None),
    (1.23, 0.154, 1.64),
    (0.862, 0.24, None),
    (-140.0, 0.15, 1.53),
    (-3.57, 0.02, None),  # 10
    (7.39, 0.244, 1.53),
    (-5.75, 0.152, None),
    (-0.636, 0.14, 1.64),
    (-1.16, 0.022, None),
    (4.19, 0.353, 1.53),  # 15
    (-1.06, 0.259, None),
    (0.0, 0.25, None),
    (1.69, 0.523, 1.54),
    (47.7, 0.036, None),
    (3.04, 0.24, 1.64),  # 20
    (1.69, 0.38, None),
    (7.91, 0.274, 1.54),
    (4.95, 0.186, None),
    (-205.0, 0.36, 1.54),
    (-2.49, 0.347, None),  # 25
    (-0.818, 0.3, 1.64),
    (-1.15, 0.072, None),
    (2.29, 1.23, 1.54),
    (1.95, 0.5, None),
    (0.0, 0.3, 1.52),  # 30
    (0.0, 0.449, None),  # 31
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
