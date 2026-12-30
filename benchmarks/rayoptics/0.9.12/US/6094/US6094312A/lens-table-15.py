"""Zoom lens, 11 elements, 1 to 6 mm, f/1.85 to 2.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d14, d16, d23
    1: (0.2, 2.35, 0.33, 0.84, 0.536),
    2: (1.79, 0.76, 0.8, 0.37, 0.530408),
    3: (2.24, 0.3, 0.59, 0.57, 0.543846),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.659, -0.04141, -0.01082, 0.01125, -0.01238),
}  # fmt: skip


def rows(d5, d11, d14, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (5.85, 0.28, 1.846659),  # 1
        (3.656, 1.36, 1.603112),
        (-165.992, 0.04, None),
        (3.005, 0.74, 1.603112),
        (7.3, d5, None),  # 5
        (7.031, 0.12, 1.806098),
        (0.994, 0.46, None),
        (-2.861, 0.12, 1.806098),
        (2.026, 0.21, None),
        (2.259, 0.44, 1.846659),  # 10
        (38.408, d11, None),
        (0.0, 0.27, None),
        (2.089, 0.73, 1.583126),
        (-1.995, d14, None),
        (-4.166, 0.2, 1.806098),  # 15
        (2.611, d16, None),
        (3.368, 0.49, 1.51633),
        (-2.981, 0.04, None),
        (2.034, 0.15, 1.846659),
        (1.16, 0.61, 1.48749),  # 20
        (-5.416, 0.49, None),
        (0.0, 1.05, 1.51633),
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
