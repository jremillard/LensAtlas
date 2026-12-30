"""Zoom lens, 9 elements, 5.2 to 15 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d17, d19, d22
    1: (17.29, 0.65, 1.0, 5.11047),
    2: (7.38, 5.25, 1.18, 5.115222),
    3: (1.6, 13.79, 1.07, 5.114161),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (1.42417, 0.000181723, -7.19447e-06, 5.75794e-07, -1.44505e-08),
    8: (-0.76096, -2.70796e-06, 1.22371e-06, -2.21855e-08, 0.0),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (14.203, 1.54, 1.6968),  # 1
        (6.333, 2.42, None),
        (-90.86, 0.8, 1.6968),
        (10.036, 1.85, None),
        (18.928, 1.19, 1.82027),  # 5
        (-217.502, d6, None),
        (0.0, 0.5, None),
        (7.841, 1.57, 1.62299),
        (62.256, 0.1, None),
        (7.121, 1.5, 1.62299),  # 10
        (8.038, 1.06, None),
        (19.797, 1.51, 1.84666),
        (5.739, 1.13, None),
        (70.922, 1.21, 1.48749),
        (-12.184, 0.11, None),  # 15
        (8.647, 1.28, 1.48749),
        (23.057, d17, None),
        (17.015, 1.11, 1.48749),
        (-615.325, d19, None),
        (0.0, 2.0, 1.5168),  # 20
        (0.0, 1.1, 1.54072),
        (0.0, d22, None),  # 22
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
