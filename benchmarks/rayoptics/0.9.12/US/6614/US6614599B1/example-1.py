"""Zoom lens, 9 elements, 4.386 to 12.642 mm, f/2.36 to 3.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.22  # no value depends on it

POSITIONS = {  # d7, d15
    1: (17.15, 1.0),
    2: (6.98, 5.01),
    3: (1.0, 11.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000437407, 2.95376e-10, -1.05245e-07, -2.15246e-09),
    9: (0.0, -0.000205174, -6.60605e-06, 8.45958e-07, -3.81345e-08),
    16: (0.0, -0.000557767, 1.64691e-05, -8.27513e-07, 1.69001e-08),
}  # fmt: skip


def rows(d7, d15):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (30.608, 1.1, 1.6968),  # 1
        (9.922, 2.42, None),
        (27.009, 0.95, 1.7859),
        (8.504, 0.1, 1.52555),
        (6.982, 2.73, None),  # 5
        (12.311, 2.23, 1.80518),
        (32.087, d7, None),
        (0.0, 0.94, None),
        (30.723, 1.6, 1.60311),
        (-12.949, 0.5, None),  # 10
        (5.242, 3.55, 1.61272),
        (-89.064, 0.5, 1.74077),
        (3.847, 2.19, None),
        (-20.881, 1.37, 1.51633),
        (-9.365, d15, None),  # 15
        (39.137, 2.46, 1.56384),
        (-9.532, 4.2, None),  # 17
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
