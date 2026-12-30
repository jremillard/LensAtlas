"""Miniature camera lens, 9 elements, 6.843 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.11663, -0.00166, 0.00256, -0.00233, 0.00117, -0.000316, 3.05e-05, 5.26e-06, -1.63e-06, 1.21e-07),
    2: (31.779, -0.0033, -0.0108, 0.0134, -0.00658, 0.00151, -6.67e-05, -4.34e-05, 8.92e-06, -5.29e-07),
    3: (-59.166, 0.00962, -0.0161, 0.0127, -0.0024, -0.00188, 0.00134, -0.000371, 4.97e-05, -2.61e-06),
    4: (11.33, 0.0315, -0.0312, 0.00788, 0.0131, -0.015, 0.00736, -0.00197, 0.000281, -1.65e-05),
    5: (-0.80073, -0.00317, -0.011, -0.0111, 0.0296, -0.0252, 0.0117, -0.00314, 0.000459, -2.81e-05),
    6: (1.5075, -0.0278, 0.0143, -0.0258, 0.0307, -0.0219, 0.00959, -0.00256, 0.000383, -2.46e-05),
    7: (-15.459, 0.00415, -0.0089, 0.00878, -0.00807, 0.00604, -0.00317, 0.00102, -0.000177, 1.24e-05),
    8: (8.2451, 0.00472, -0.00778, 0.00567, -0.00265, 0.00127, -0.000686, 0.000255, -4.9e-05, 3.71e-06),
    9: (86.464, -0.00604, -0.0167, 0.0274, -0.0285, 0.0186, -0.00769, 0.00195, -0.000275, 1.66e-05),
    10: (934.63, -0.0197, 0.00783, -0.00701, 0.00367, -0.00144, 0.000398, -7.35e-05, 8.23e-06, -4.4e-07),
    11: (21.837, -0.0375, 0.0199, -0.0147, 0.00815, -0.00301, 0.000663, -8.19e-05, 5.24e-06, -1.38e-07),
    12: (599.56, -0.0355, 0.016, -0.0145, 0.0077, -0.00225, 0.000359, -2.89e-05, 8.41e-07, 7.34e-09),
    13: (-0.06942, 0.0166, -0.0107, -0.00165, 0.00283, -0.000967, 0.000172, -1.74e-05, 9.52e-07, -2.17e-08),
    14: (4.2788, -0.00221, -0.0108, 0.00639, -0.00217, 0.000473, -6.31e-05, 4.94e-06, -2.08e-07, 3.69e-09),
    15: (-0.67603, -0.0184, 0.00226, -0.000387, 2.76e-06, 5.11e-06, -5.35e-07, 2.43e-08, -5.34e-10, 4.6e-12),
    16: (8.0251, 0.016, -0.00418, 0.000574, -8.6e-05, 1.04e-05, -7.52e-07, 3.04e-08, -6.33e-10, 5.27e-12),
    17: (-3.3853, -0.0323, 0.00531, -0.000472, 3.74e-05, -2.65e-06, 1.34e-07, -4.13e-09, 6.97e-11, -4.94e-13),
    18: (-0.62165, -0.0322, 0.00553, -0.00079, 8.1e-05, -5.51e-06, 2.38e-07, -6.22e-09, 9.03e-11, -5.58e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.196, 1.166, 1.5916),  # 1
    (19.441, 0.047, None),
    (25.788, 0.328, 1.6032),
    (16.344, 0.051, None),
    (4.766, 0.29, 1.68),  # 5
    (3.192, 0.504, None),
    (-23.161, 0.228, 1.68),
    (-22.876, 0.095, None),
    (18.769, 0.572, 1.5441),
    (70.201, 0.435, None),  # 10
    (19.916, 0.521, 1.5441),
    (298.041, 0.184, None),
    (-4.412, 0.581, 1.6359),
    (-7.891, 0.168, None),
    (3.36, 0.775, 1.5441),  # 15
    (47.146, 1.304, None),
    (-7.767, 0.705, 1.5441),
    (4.596, 0.5, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.111, None),  # 20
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
