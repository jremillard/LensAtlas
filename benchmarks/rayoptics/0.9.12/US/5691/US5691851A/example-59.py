"""Zoom lens, 6 elements, 28.84 to 90.01 mm, f/3.46 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d9, d11, d13
    1: (1.98, 3.94, 2.86, 1.16, 16.95, 6.356893),
    2: (2.66, 9.24, 6.21, 3.33, 5.44, 36.89849),
    3: (4.17, 0.81, 7.57, 6.25, 3.37, 66.5377),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.03345, 6.074e-06, -1.144e-08, -1.574e-11),
    4: (17.89, -7.283e-06, -4.857e-08, -8.63e-11),
    5: (0.1336, 0.0, 1.09e-07, -2.087e-09),
    8: (6.635, -2.746e-06, -3.565e-08, 3.803e-08),
    11: (-0.9879, -3.036e-05, -2.304e-08, -1.023e-09),
    12: (-0.285, 7.882e-06, -6.264e-08, -4.413e-11),
}  # fmt: skip


def rows(d2, d4, d6, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-65.83, 1.3, 1.49699),  # 1
        (249.68, d2, None),
        (-691.61, 1.6, 1.49699),
        (54.33, d4, None),
        (13.16, 2.5, 1.51633),  # 5
        (-993.17, d6, None),
        (0.0, 1.0, None),
        (-19.61, 2.5, 1.80518),
        (-78.22, d9, None),
        (-2685.7, 4.0, 1.77249),  # 10
        (-15.54, d11, None),
        (-14.51, 1.8, 1.63999),
        (-137.9, d13, None),  # 13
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
