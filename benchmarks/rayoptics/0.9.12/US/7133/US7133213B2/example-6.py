"""Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (2.01, 14.3, 0.99, 11.86, 38.483471),
    2: (13.67, 7.27, 7.39, 5.46, 44.954057),
    3: (29.54, 2.98, 11.29, 1.56, 48.85777),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8114, 2.7636e-05, -7.0377e-08, 1.9801e-10, -1.172e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (133.3025, 1.8, 1.84666),  # 1
        (64.0775, 6.3, 1.6516),
        (-866.396, 0.1, None),
        (40.323, 5.1, 1.713),
        (76.7157, d5, None),  # 5
        (101.5185, 0.05, 1.55389),
        (63.6067, 1.2, 1.83481),
        (11.1203, 5.75, None),
        (-30.7891, 0.8, 1.83481),
        (39.3762, 0.1, None),  # 10
        (26.2881, 4.1, 1.84666),
        (-27.5261, 1.3, None),
        (-17.861, 0.9, 1.83481),
        (-36.3504, d14, None),
        (66.0776, 1.0, 1.84666),  # 15
        (24.193, 3.0, 1.49782),
        (-33.5672, 0.1, None),
        (22.5321, 2.8, 1.48749),
        (-89.0254, d19, None),
        (-90.3887, 2.6, 1.84666),  # 20
        (-20.1007, 0.25, None),
        (-17.9853, 1.0, 1.83481),
        (61.9801, d23, None),
        (-3844.0063, 4.4, 1.49782),
        (-19.1035, 0.1, None),  # 25
        (62.3257, 3.85, 1.60311),
        (-39.2402, 1.2, None),
        (-23.4964, 1.1, 1.80518),
        (-66.1545, d29, None),  # 29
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
