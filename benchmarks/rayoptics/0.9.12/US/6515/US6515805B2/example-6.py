"""Zoom lens, 5 elements, 1.8 to 5.2 mm, f/2.2 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.09  # no value depends on it

POSITIONS = {  # d2, d7, d11
    1: (4.826, 0.4, 0.3302374),
    2: (1.821, 2.454, 0.3310465),
    3: (0.911, 4.296, 0.3012849),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0079845, 0.00018758, -7.9325e-05, 3.7777e-06),
    2: (0.0, -0.0070403, 0.013718, -0.003135, 0.0002983),
    4: (0.0, -0.011093, 0.009298, -0.0053782, 0.00092193),
    7: (0.0, 0.0041827, 0.082585, -0.15599, 0.11075),
    9: (0.0, 0.038672, -0.012082, -0.0043639, 0.0018801),
}  # fmt: skip


def rows(d2, d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-11.542, 0.9, 1.522),  # 1
        (2.8, d2, None),
        (0.0, 0.3, None),
        (2.391, 1.8, 1.80518),
        (2.567, 0.1, None),  # 5
        (2.57, 1.124, 1.522),
        (-10.043, d7, None),
        (3.001, 1.0, 1.58913),
        (4.9, 0.836, None),
        (0.0, 0.7, 1.5168),  # 10
        (0.0, d11, None),  # 11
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
