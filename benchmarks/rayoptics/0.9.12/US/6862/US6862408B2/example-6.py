"""Zoom lens, 8 elements, 3.76 to 10.853 mm, f/2.89 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.19  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (21.11, 1.0, 0.78),
    2: (8.25, 4.21, 1.23),
    3: (1.8, 11.45, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-0.617, -1.93253e-05, -2.75457e-07, -6.46843e-10, -3.955e-10),
    8: (-0.087, -8.72704e-05, 8.8263e-07, -2.16086e-07, 2.0392e-09),
    15: (0.548, -0.000159439, -1.63544e-07, -9.44027e-09, -9.77603e-16),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (32.911, 0.8, 1.62299),  # 1
        (11.068, 2.78, None),
        (15.252, 0.8, 1.7725),
        (5.879, 3.27, None),
        (10.978, 2.82, 1.84666),  # 5
        (19.975, d6, None),
        (0.0, 1.6, None),
        (29.758, 1.31, 1.7725),
        (-32.015, 0.1, None),
        (6.838, 3.45, 1.7859),  # 10
        (1130.844, 0.75, 1.84666),
        (4.987, 1.72, None),
        (-345.379, 1.59, 1.48749),
        (-11.493, d14, None),
        (12.194, 3.27, 1.497),  # 15
        (-18.566, d16, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.44, 1.54771),
        (0.0, 0.5, None),
        (0.0, 0.7, 1.51633),  # 20
        (0.0, 1.2, None),  # 21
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
