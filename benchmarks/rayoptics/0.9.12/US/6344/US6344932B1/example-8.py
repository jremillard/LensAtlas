"""Zoom lens, 11 elements, 1 to 11.74 mm, f/1.65 to 2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d16, d19, d21
    1: (0.12, 2.91, 1.58, 1.19, 0.517918),
    2: (2.27, 0.76, 0.56, 2.22, 0.510066),
    3: (2.68, 0.35, 1.52, 1.25, 0.516222),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (-0.0886779, -0.0357128, 0.000477429, -0.00272979, -0.000121393, 0.0),
    17: (-14.2386, 0.0671958, -0.047032, -0.00615653, 0.0484348, -0.0277264),
}  # fmt: skip


def rows(d5, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (7.025, 0.24, 1.84666),  # 1
        (3.865, 1.36, 1.696797),
        (-44.009, 0.04, None),
        (3.157, 0.68, 1.603112),
        (6.783, d5, None),  # 5
        (7.142, 0.12, 1.882997),
        (1.082, 0.57, None),
        (-1.352, 0.28, 1.66532),
        (1.652, 0.34, 1.84666),
        (36.643, d10, None),  # 10
        (0.0, 0.19, None),
        (1.683, 0.81, 1.58313),
        (-5.036, 0.12, 1.84666),
        (-5.732, 0.04, None),
        (2.2, 0.13, 1.84666),  # 15
        (1.486, d16, None),
        (2.799, 0.56, 1.58313),
        (-2.485, 0.12, 1.84666),
        (-4.145, d19, None),
        (0.0, 0.71, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
