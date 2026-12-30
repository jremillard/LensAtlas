"""Zoom lens, 9 elements, 6.62 to 45.63 mm, f/3.4 to 5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.52, 14.73, 4.18, 5.05),
    2: (6.36, 7.76, 9.77, 5.55),
    3: (11.56, 0.74, 14.11, 3.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 4.76967e-05, -9.03295e-08, 5.74061e-10, -3.25169e-12, 0.0),
    5: (0.0, 0.000661548, -6.48944e-06, 1.04474e-07, -4.14549e-10, 0.0),
    12: (0.0, -0.00112574, -1.51196e-05, -3.78767e-06, 3.6074e-07, 0.0),
    13: (0.0, 0.000869087, 4.01657e-05, -6.48254e-06, 1.0557e-06, 0.0),
    17: (0.0, 0.000226505, 5.26489e-06, 3.2667e-09, -8.79532e-09, 1.86304e-10),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (48.78, 0.79, 1.92286),  # 1
        (23.393, 0.15, None),
        (16.249, 3.55, 1.6935),
        (-35.464, d4, None),
        (-13.697, 0.9, 1.52542),  # 5
        (24.869, 1.53, None),
        (-11.22, 0.65, 1.883),
        (12.355, 0.25, None),
        (17.922, 1.73, 1.94595),
        (-52.553, d10, None),  # 10
        (0.0, 0.5, None),
        (4.18, 2.5, 1.51633),
        (-20.541, 0.15, None),
        (5.398, 0.9, 1.48749),
        (6.09, 0.45, 2.00069),  # 15
        (3.199, d16, None),
        (19.649, 3.14, 1.52542),
        (-17.808, d18, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.37, None),  # 22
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
