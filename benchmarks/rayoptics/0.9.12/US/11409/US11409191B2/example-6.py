"""Projection lens, 32 elements, 5.686 mm, f/2.401. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 52
EPD = 0.28  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 4.387e-06, -2.3855e-09, 1.2418e-12, -2.2387e-16, 0.0),
    38: (0.0, 1.8717e-05, -2.9859e-08, 4.1374e-11, -4.0688e-14, 1.7008e-17),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (83.582, 5.61, 1.834),  # 1
    (46.688, 9.922, None),
    (62.384, 4.103, 1.91082),
    (37.498, 15.77, None),
    (706.256, 6.16, 1.80835),  # 5
    (78.641, 5.271, None),
    (142.504, 2.762, 1.80518),
    (37.524, 14.951, None),
    (-84.063, 2.266, 1.80518),
    (70.699, 16.575, None),  # 10
    (-26.458, 2.598, 1.84666),
    (-76.584, 5.793, None),
    (-54.186, 8.36, 1.9165),
    (-38.339, 1.0, None),
    (-274.154, 12.217, 1.834),  # 15
    (-59.597, 0.2, None),
    (98.283, 8.463, 1.8),
    (0.0, 71.904, None),
    (-65.779, 1.467, 1.64769),
    (44.065, 3.713, None),  # 20
    (88.632, 6.625, 1.437),
    (-44.943, 0.3, None),
    (91.708, 6.005, 1.437),
    (-69.118, 2.0, None),
    (80.851, 1.891, 1.834),  # 25
    (35.147, 5.136, None),
    (58.774, 8.152, 1.437),
    (-85.779, 0.3, None),
    (83.144, 11.589, 1.437),
    (-38.161, 0.3, None),  # 30
    (-57.852, 2.4, 1.834),
    (0.0, 6.421, None),
    (69.265, 10.826, 1.437),
    (-45.174, 0.3, None),
    (-100.964, 2.416, 1.6727),  # 35
    (28.474, 12.593, None),
    (200.231, 8.68, 1.80835),
    (-43.913, 3.5, None),
    (91.121, 6.579, 1.80518),
    (-182.546, 3.97, None),  # 40
    (39.363, 6.551, 1.651),
    (123.553, 7.5, None),
    (0.0, 16.801, None),
    (-26.718, 4.707, 1.5168),
    (-19.484, 2.082, None),  # 45
    (-19.266, 1.278, 1.62004),
    (33.6, 7.013, None),
    (-44.709, 5.131, 1.84666),
    (-22.609, 14.802, None),
    (-70.191, 5.173, 1.5168),  # 50
    (-25.069, 25.022, None),
    (0.0, 7.348, None),
    (34.984, 7.295, 1.437),
    (-37.828, 2.569, None),
    (-31.395, 1.383, 1.8061),  # 55
    (46.299, 0.305, None),
    (27.848, 8.532, 1.437),
    (-36.751, 0.3, None),
    (56.629, 4.007, 1.59282),
    (-131.973, 8.057, None),  # 60
    (-21.238, 1.457, 1.834),
    (73.424, 3.637, None),
    (0.0, 7.571, 1.55032),
    (-28.565, 2.199, None),
    (-543.428, 6.669, 1.80518),  # 65
    (-38.343, 19.0, None),
    (0.0, 26.0, 1.5168),
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),
    (0.0, 1.5, None),  # 70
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
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
