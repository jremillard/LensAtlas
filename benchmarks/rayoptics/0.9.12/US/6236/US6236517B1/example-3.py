"""Zoom lens, 12 elements, 28.85 to 101 mm, f/3.3 to 9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d10, d16, d22
    1: (1.23, 8.73, 0.79, 10.75, 7.295796),
    2: (2.21, 4.75, 4.84, 4.72, 25.875035),
    3: (5.15, 0.81, 8.26, 0.85, 55.335138),
}

ASPHERES = {  # surface: K, A4, A6, A8
    12: (4.963, -6.074e-05, -3.607e-07, -3.331e-09),
    16: (-2.664, -0.0001127, 1.634e-07, -1.376e-09),
}  # fmt: skip


def rows(d2, d6, d10, d16, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (424.11, 2.4, 1.51633),  # 1
        (-60.06, d2, None),
        (-38.54, 1.2, 1.804),
        (19.56, 1.35, None),
        (21.49, 2.9, 1.84665),  # 5
        (176.01, d6, None),
        (15.65, 0.9, 1.84665),
        (11.27, 4.5, 1.48749),
        (-21.44, 0.9, 1.84665),
        (-29.88, d10, None),  # 10
        (0.0, 3.0, None),
        (-24.67, 2.55, 1.80518),
        (-47.29, 0.5, None),
        (-36.54, 1.0, 1.65159),
        (155.75, 5.8, 1.77249),  # 15
        (-14.23, d16, None),
        (-28.76, 2.3, 1.84665),
        (-20.2, 0.3, None),
        (-25.76, 1.3, 1.69679),
        (-80.69, 3.51, None),  # 20
        (-18.83, 1.5, 1.77249),
        (431.9, d22, None),  # 22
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
