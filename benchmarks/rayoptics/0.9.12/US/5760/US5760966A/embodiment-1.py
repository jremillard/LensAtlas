"""Zoom lens, embodiment 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d16, d18, d26
    1: (0.5, 31.19, 1.53, 8.06, 4.422646),
    2: (18.09, 13.6, 4.94, 4.65, 4.434883),
    3: (29.74, 1.95, 2.14, 7.45, 4.45581),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-4.946435, 0.0001021714, -1.093433e-06, -6.955091e-10, -2.446324e-11),
}  # fmt: skip


def rows(d5, d10, d16, d18, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (60.466, 1.1, 1.84666),  # 1
        (31.632, 5.91, 1.62299),
        (-307.288, 0.1, None),
        (30.39, 3.6, 1.62299),
        (97.91, d5, None),  # 5
        (150.0, 0.62, 1.72),
        (8.243, 2.82, None),
        (-12.211, 0.61, 1.72),
        (7.51, 2.85, 1.78471),
        (88.168, d10, None),  # 10
        (0.0, 1.4, None),
        (24.747, 3.13, 1.497),
        (-10.772, 0.75, 1.78471),
        (-16.894, 0.1, None),
        (15.0438, 2.6, 1.58913),  # 15
        (-39.581, d16, None),
        (-33.336, 0.55, 1.62041),
        (14.991, d18, None),
        (19.077, 1.7, 1.65844),
        (-20.501, 0.1, None),  # 20
        (18.634, 0.55, 1.80609),
        (6.194, 0.26, None),
        (8.15, 1.98, 1.56907),
        (-58.253, 1.0, None),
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
