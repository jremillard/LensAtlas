"""Zoom lens, 12 elements, 28.74 to 101.17 mm, f/4.33 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10, d16, d22
    1: (1.05, 11.24, 1.47, 12.97, 7.137289),
    2: (2.26, 6.44, 4.14, 5.1, 28.687581),
    3: (4.97, 0.85, 6.17, 0.8, 61.984635),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (4.415, -4.331e-05, -1.859e-07, -6.129e-10),
}  # fmt: skip


def rows(d2, d6, d10, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (639.62, 2.5, 1.51633),  # 1
        (-56.09, d2, None),
        (-41.05, 1.2, 1.804),
        (19.48, 1.64, None),
        (23.15, 2.75, 1.84665),  # 5
        (160.15, d6, None),
        (15.9, 0.9, 1.84665),
        (11.73, 4.8, 1.48749),
        (-21.42, 0.9, 1.84665),
        (-28.84, d10, None),  # 10
        (0.0, 1.5, None),
        (-27.14, 1.6, 1.80518),
        (-48.22, 1.36, None),
        (-38.16, 2.0, 1.65159),
        (-26.71, 3.5, 1.77249),  # 15
        (-15.71, d16, None),
        (-34.31, 2.3, 1.84665),
        (-21.84, 0.91, None),
        (-32.78, 1.3, 1.69679),
        (-58.16, 3.21, None),  # 20
        (-18.28, 1.5, 1.77249),
        (223.19, d22, None),  # 22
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
