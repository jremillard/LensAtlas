"""Telephoto lens, 7 elements, 15.35 mm, f/3.838. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.77  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    4: (-0.129, -3.21e-16, 1.96e-15, -4.25e-15, 4.54e-15, -2.71e-15, 9.48e-16, -1.92e-16, 2.07e-17, -9.07e-19),
    5: (4.89, 0.0203, -0.00346, -0.000347, 0.000266, -4.82e-05, 4.4e-06, -2.22e-07, 5.94e-09, -6.57e-11),
    6: (7.73, 0.0212, -0.00994, 0.0143, -0.015, 0.00898, -0.00323, 0.000689, -7.98e-05, 3.84e-06),
    7: (-42.5, -0.0381, 0.0665, -0.0112, -0.0409, 0.0413, -0.0192, 0.00492, -0.000675, 3.89e-05),
    8: (-22.4, -0.0474, 0.12, -0.105, 0.0514, -0.0145, 0.00237, -0.000211, 8.82e-06, -1.03e-07),
    9: (12.3, 0.0263, -0.0223, 0.00661, -0.000956, 7.15e-05, -2.18e-06, -4.16e-08, 4.61e-09, -8.93e-11),
    10: (30.7, -0.0182, 0.00302, -0.00339, 0.000639, 0.00046, -0.000471, 0.00016, -2.33e-05, 1.25e-06),
    11: (59.0, 5.36e-14, -1.01e-12, 6.95e-12, -2.39e-11, 4.68e-11, -5.43e-11, 3.7e-11, -1.37e-11, 2.11e-12),
    12: (5.45, -0.0023, 0.000609, -5.73e-05, 3.17e-06, -1.05e-07, 2.12e-09, -4.47e-11, 7.1e-12, -1.02e-12),
    13: (12.6, -0.00257, -6.92e-05, 1.19e-05, -4.35e-07, 7.96e-09, -8.09e-11, -7.7e-13, 4.28e-13, -5.85e-14),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.7, 1.722),  # 1
    (0.0, 2.7, 1.722),
    (0.0, 0.05, None),
    (3.2465, 1.9937, 1.536),
    (-10.7362, 0.03, None),  # 5
    (-12.6954, 0.6617, 1.667),
    (-3.678, 0.077, None),
    (-2.5204, 0.4051, 1.645),
    (5.9253, 0.4383, None),
    (8.5076, 1.0, 1.667),  # 10
    (-69.172, 0.1972, None),
    (-4.2792, 1.0, 1.536),
    (-8.1054, 3.2485, None),
    (0.0, 0.21, 1.518),
    (0.0, 5.047, None),  # 15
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
