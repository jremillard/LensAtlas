"""Zoom projection lens, 14 elements, 19.42 to 32.05 mm, f/1.75 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.97  # no value depends on it

POSITIONS = {  # d8, d11, d14, d16, d24, d28
    1: (25.07, 0.7, 24.22, 2.87, 0.6, 11.80834),
    2: (1.33, 0.7, 0.67, 25.53, 25.23, 11.81621),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.567e-05, -3.486e-08, 1.005e-10, -1.441e-13, 1.235e-16),
    4: (0.0, 8.84e-06, -5.126e-08, 1.695e-10, -3.432e-13, 4.314e-16),
    21: (0.0, -1.434e-05, -4.971e-08, 5.175e-10, -2.528e-12, 5.126e-15),
    22: (0.0, -8.967e-06, -3.292e-08, 2.392e-10, -9.261e-13, 1.463e-15),
}  # fmt: skip


def rows(d8, d11, d14, d16, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (72.03, 2.8, 1.51633),  # 1
        (26.57, 7.6, None),
        (116.21, 4.0, 1.52996),
        (28.4, 15.47, None),
        (-28.59, 2.0, 1.61272),  # 5
        (210.52, 1.31, None),
        (-706.97, 4.99, 1.834),
        (-49.69, d8, None),
        (283.64, 8.03, 1.7495),
        (-35.36, 2.0, 1.80518),  # 10
        (-137.29, d11, None),
        (44.41, 5.09, 1.6968),
        (680.82, 10.0, None),
        (0.0, d14, None),
        (53.89, 2.32, 1.48749),  # 15
        (250.69, d16, None),
        (-41.36, 2.78, 1.60311),
        (-19.12, 1.2, 1.834),
        (25.82, 5.04, 1.48749),
        (-60.72, 3.88, None),  # 20
        (-209.2, 3.5, 1.52996),
        (-128.51, 0.5, None),
        (230.9, 7.57, 1.60311),
        (-31.72, d24, None),
        (116.77, 4.46, 1.61272),  # 25
        (-105.28, 2.0, None),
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
