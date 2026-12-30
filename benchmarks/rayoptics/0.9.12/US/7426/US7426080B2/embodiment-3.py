"""Zoom projection lens, 14 elements, 19.42 to 27.18 mm, f/1.75 to 2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.97  # no value depends on it

POSITIONS = {  # d8, d14, d16, d24, d28
    1: (17.9, 25.01, 2.99, 0.6, 11.79569),
    2: (2.21, 9.43, 19.36, 15.5, 11.79856),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.641e-05, -3.528e-08, 1.022e-10, -1.518e-13, 1.294e-16),
    4: (0.0, 1.01e-05, -4.988e-08, 1.667e-10, -3.81e-13, 5.116e-16),
    21: (0.0, -1.678e-05, -5.448e-08, 5.14e-10, -2.627e-12, 5.195e-15),
    22: (0.0, -9.868e-06, -2.984e-08, 2.018e-10, -7.819e-13, 1.176e-15),
}  # fmt: skip


def rows(d8, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (57.28, 2.8, 1.60311),  # 1
        (26.32, 6.86, None),
        (85.88, 4.0, 1.52996),
        (26.0, 15.17, None),
        (-31.67, 2.0, 1.60311),  # 5
        (95.56, 1.47, None),
        (302.88, 4.91, 1.834),
        (-65.49, d8, None),
        (-511.25, 2.0, 1.80518),
        (41.91, 8.86, 1.7495),  # 10
        (-94.53, 0.15, None),
        (41.62, 5.53, 1.7725),
        (553.88, 10.0, None),
        (0.0, d14, None),
        (65.36, 1.96, 1.48749),  # 15
        (-11844.44, d16, None),
        (-30.32, 2.84, 1.60311),
        (-16.87, 1.2, 1.834),
        (31.24, 5.49, 1.48749),
        (-38.72, 2.78, None),  # 20
        (-80.94, 3.5, 1.52996),
        (-68.0, 0.5, None),
        (329.52, 7.96, 1.60311),
        (-29.63, d24, None),
        (81.12, 5.05, 1.48749),  # 25
        (-112.06, 2.0, None),
        (0.0, 31.34, 1.51633),
        (0.0, d28, None),  # 28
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
