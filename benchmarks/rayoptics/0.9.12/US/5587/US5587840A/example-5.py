"""Zoom lens, 6 elements, 31.1 to 89.16 mm, f/3.91 to 8.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d11, d13
    1: (0.85, 2.97, 11.18, 7.470447),
    2: (7.95, 9.93, 4.23, 28.669114),
    3: (14.17, 12.88, 1.28, 49.922836),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 0.00010266, -2.28136e-07, 2.60121e-08, -2.72152e-10),
    12: (-0.493741, 5.5037e-05, 4.3806e-07, -4.16066e-09, 1.24369e-11),
}  # fmt: skip


def rows(d4, d6, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (113.172, 3.87, 1.51633),  # 1
        (-56.626, 0.15, None),
        (-51.758, 1.5, 1.805181),
        (-1251.512, d4, None),
        (13.351, 3.47, 1.621021),  # 5
        (20.288, d6, None),
        (0.0, 2.65, None),
        (-8.978, 1.25, 1.805181),
        (-12.6, 0.7, None),
        (56.478, 4.71, 1.583126),  # 10
        (-12.206, d11, None),
        (-12.63, 2.51, 1.6779),
        (-180.398, d13, None),  # 13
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
