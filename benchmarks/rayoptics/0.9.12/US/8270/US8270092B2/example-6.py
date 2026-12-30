"""Projection zoom lens, 11 elements, 1 to 1.6 mm, f/1.66 to 2.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d8, d10, d19, d23
    1: (1.38, 1.372, 0.23, 0.026, 0.01042677),
    2: (0.766, 0.977, 0.713, 0.551, 0.0110451),
    3: (0.594, 0.707, 0.925, 0.781, 0.01127936),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14
    1: (-30.9814, 0.3006, -0.036085, -0.39808, 0.32058, -0.066135, 0.10473, -0.071731, -0.26076, 0.46224, -0.29164, 0.066945),
    2: (-62.5069, 0.46125, -0.44373, 0.49617, -0.71886, 0.25903, 0.30915, -0.22879, 0.17938, -0.274, 0.16169, -0.032499),
}  # fmt: skip


def rows(d4, d8, d10, d19, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (-3.192, 0.205, 1.491),  # 1
        (14.431, 0.467, None),
        (-2.944, 0.084, 1.5163),
        (1.614, d4, None),
        (43.313, 0.179, 1.834),  # 5
        (-4.544, 0.017, None),
        (2.075, 0.232, 1.6968),
        (11.271, d8, None),
        (1.84, 0.227, 1.4875),
        (-10.62, d10, None),  # 10
        (-3.439, 0.055, 1.8467),
        (1.655, 0.065, None),
        (11.046, 0.19, 1.834),
        (-2.172, 0.093, None),
        (-0.912, 0.067, 1.8052),  # 15
        (3.963, 0.35, 1.5163),
        (-1.215, 0.021, None),
        (18.336, 0.268, 1.8052),
        (-1.995, d19, None),
        (3.581, 0.276, 1.5163),  # 20
        (-3.348, 0.594, None),
        (0.0, 1.349, 1.5163),
        (0.0, d23, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
