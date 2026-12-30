"""Zoom lens, 12 elements, 5.1 to 48.7 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.26  # no value depends on it

POSITIONS = {  # d5, d10, d15, d19, d23
    1: (0.5, 11.95, 0.1, 0.1, 3.547399),
    2: (12.2, 4.45, 1.73, 1.5, 7.21632),
    3: (25.33, 0.5, 2.27, 2.51, 6.656855),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 0.0016707, -7.2678e-05, 3.8164e-06, -9.7108e-08, 1.3849e-09),
    7: (0.0, 0.0021363, -7.2211e-05, 1.3967e-05, -2.1014e-06, 1.7922e-07),
    14: (0.0, -0.0021116, 3.3909e-06, 1.5548e-05, -2.106e-06, 4.4257e-08),
    15: (0.0, 0.000864, 0.00012827, 3.1963e-05, -1.2613e-06, -2.3114e-08),
    18: (0.0, -0.0028615, -0.00034293, 2.5942e-05, -4.1886e-07, -7.268e-09),
    19: (0.0, -0.0016348, -0.00019588, 2.5465e-05, 3.9059e-07, 3.8164e-09),
}  # fmt: skip


def rows(d5, d10, d15, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (65.256, 0.6, 1.848976),  # 1
        (24.009, 2.5, 1.48749),
        (-148.204, 0.27, None),
        (21.665, 2.1, 1.611757),
        (103.583, d5, None),  # 5
        (-50.965, 2.0, 1.48749),
        (9.858, 1.4, None),
        (-7.07, 0.6, 1.7545),
        (11.644, 0.87, 1.7985),
        (-413.642, d10, None),  # 10
        (0.0, 0.1, None),
        (4.401, 2.83, 1.660032),
        (-12.17, 0.1, None),
        (-35.405, 0.81, 1.836876),
        (5.191, d15, None),  # 15
        (4.187, 3.42, 1.502624),
        (9.593, 0.62, None),
        (86.461, 1.04, 1.749313),
        (-16.471, d19, None),
        (16.938, 0.6, 1.814656),  # 20
        (5.209, 1.68, None),
        (5.845, 1.18, 1.48749),
        (50.689, d23, None),  # 23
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
