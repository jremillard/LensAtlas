"""Zoom lens, 16 elements, 28.8 to 290 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d20, d28
    1: (1.0, 42.863, 2.953, 0.3, 37.497471),
    2: (37.006, 20.075, 1.5, 1.98, 64.430804),
    3: (58.853, 1.04, 1.2, 6.108, 76.906882),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, -6.4651e-06, -8.6721e-09, 3.018e-11, -1.2534e-13),
}  # fmt: skip


def rows(d5, d10, d15, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (111.532, 1.8, 1.80518),  # 1
        (69.989, 9.11, 1.48749),
        (-362.277, 0.2, None),
        (77.898, 5.5, 1.497),
        (315.295, d5, None),  # 5
        (91.777, 1.1, 1.6968),
        (19.515, 8.83, None),
        (-30.416, 1.0, 1.83481),
        (30.013, 5.0, 1.84666),
        (-110.037, d10, None),  # 10
        (0.0, 1.5, None),
        (42.747, 3.5, 1.48749),
        (-3334.111, 0.0, None),
        (21.649, 5.0, 1.48749),
        (68.825, d15, None),  # 15
        (46.635, 1.5, 1.834),
        (16.015, 8.05, 1.48749),
        (349.629, 0.2, None),
        (31.379, 4.8, 1.72),
        (-137.742, d20, None),  # 20
        (276.172, 5.0, 1.80518),
        (-29.725, 1.0, 1.834),
        (18.386, 1.28, None),
        (29.896, 5.3, 1.48749),
        (-18.43, 1.5, None),  # 25
        (-16.043, 1.0, 1.83481),
        (365.446, 3.7, 1.71736),
        (-51.668, d28, None),  # 28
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
