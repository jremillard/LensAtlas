"""Zoom lens, 7 elements, 4.4 to 8.8 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.22  # no value depends on it

POSITIONS = {  # d4, d10, d16
    1: (3.63, 2.14, 0.708588),
    2: (1.58, 3.59, 0.704131),
    3: (0.14, 5.65, 0.677339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.856, -0.000531098, 0.000290922, -6.35097e-05, 5.38366e-06),
    6: (0.057, -0.000233967, 6.09317e-06, 8.12573e-05, -1.66984e-05),
    8: (-33.94, -0.00148982, -0.00135589, 0.0, 0.0),
    14: (0.0, 0.00717227, -0.00062367, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-8.544, 0.6, 1.6935),  # 1
        (5.795, 0.44, None),
        (7.279, 0.67, 1.84666),
        (19.919, d4, None),
        (0.0, 0.1, None),  # 5
        (3.655, 1.38, 1.6935),
        (-14.166, 0.1, None),
        (9.263, 0.99, 1.788),
        (-2.793, 0.6, 1.68893),
        (3.038, d10, None),  # 10
        (44.064, 1.6, 1.788),
        (-4.323, 0.16, None),
        (-3.912, 1.6, 1.51633),
        (-18.192, 0.1, None),
        (0.0, 0.5, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
