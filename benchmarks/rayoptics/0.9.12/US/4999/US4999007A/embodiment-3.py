"""Zoom lens, 6 elements, 6.5 to 13 mm, f/2.8 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.32  # no value depends on it

POSITIONS = {  # d4, d5, d13
    1: (32.171, 4.12, 13.62142),
    2: (18.876, 3.16, 14.58132),
    3: (5.0, 1.0, 16.74097),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, -6.2284e-05, 4.4367e-07, -1.0183e-08),
}  # fmt: skip


def rows(d4, d5, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (29.0559, 2.1752, 1.6779),  # 1
        (12.5083, 6.0503, None),
        (11.7655, 2.279, 1.69895),
        (10.3647, d4, None),
        (0.0, d5, None),  # 5
        (9.3732, 1.9346, 1.697),
        (536.7007, 2.1171, None),
        (-8.4278, 1.763, 1.69895),
        (12.9798, 0.7974, None),
        (84.0854, 1.5599, 1.6779),  # 10
        (-12.061, 0.2482, None),
        (65.4025, 1.5787, 1.6779),
        (-11.8216, d13, None),  # 13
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
