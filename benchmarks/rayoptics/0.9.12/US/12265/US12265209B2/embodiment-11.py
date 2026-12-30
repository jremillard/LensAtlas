"""Microscope built into a smartphone, 1x, embodiment 11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.069  # no value depends on it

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
    (1.6892, 0.523, 1.54),
    (47.847, 0.036, None),
    (3.0395, 0.24, 1.64),  # 20
    (1.6863, 0.38, None),
    (7.9365, 0.274, 1.54),
    (4.9505, 0.186, None),
    (-205.34, 0.36, 1.54),
    (-2.4938, 0.347, None),  # 25
    (-0.81967, 0.3, 1.64),
    (-1.1494, 0.072, None),
    (2.2936, 1.23, 1.54),
    (1.9455, 0.5, None),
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
