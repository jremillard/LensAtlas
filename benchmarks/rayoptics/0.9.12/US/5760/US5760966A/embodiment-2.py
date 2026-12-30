"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.19  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d26
    1: (0.5, 30.93, 1.69, 8.32, 4.422661),
    2: (17.87, 13.56, 5.28, 4.73, 4.448259),
    3: (29.48, 1.95, 1.58, 8.43, 4.467055),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-4.888957, 9.328906e-05, -1.012362e-06, 1.399403e-10, -2.327075e-11),
}  # fmt: skip


def rows(d5, d10, d16, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (56.504, 1.1, 1.84666),  # 1
        (30.528, 5.25, 1.62299),
        (-402.505, 0.1, None),
        (30.513, 3.36, 1.62299),
        (99.82, d5, None),  # 5
        (80.0, 0.62, 1.72),
        (8.592, 2.69, None),
        (-12.066, 0.61, 1.72),
        (7.522, 2.71, 1.78471),
        (54.54, d10, None),  # 10
        (0.0, 1.4, None),
        (23.729, 3.13, 1.497),
        (-11.076, 0.75, 1.78471),
        (-17.136, 0.1, None),
        (15.29045, 2.6, 1.58913),  # 15
        (-42.741, d16, None),
        (-37.542, 0.55, 1.62041),
        (14.822, d18, None),
        (20.455, 1.7, 1.65844),
        (-20.98, 0.1, None),  # 20
        (20.219, 0.55, 1.80609),
        (6.299, 0.26, None),
        (8.066, 1.98, 1.56907),
        (-52.335, 1.0, None),
        (0.0, 3.69, 1.51633),  # 25
        (0.0, d26, None),  # 26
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
