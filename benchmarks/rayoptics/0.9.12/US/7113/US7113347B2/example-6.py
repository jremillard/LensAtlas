"""Zoom lens, 6 elements, 5.5 to 9.17 mm, f/2.9 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d10, d12, d14
    1: (7.52, 4.91, 3.41, 0.997792),
    2: (4.27, 9.63, 1.68, 0.999998),
    3: (1.72, 13.06, 1.23, 1.008562),
    4: (5.89, 7.43, 2.38, 1.002732),
    5: (2.88, 11.5, 1.3, 0.998935),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.973942, 0.00143792, 2.73074e-05, 1.56359e-06),
    6: (12.7994, -0.00078539, -6.33445e-05, -9.01039e-07),
    10: (0.847026, 0.00128637, 2.36015e-05, 7.5479e-06),
    11: (0.0, -0.000437109, 1.62332e-05, -1.26788e-06),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (20.453, 1.2, 1.7725),  # 1
        (3.694, 0.9, None),
        (5.082, 2.1, 1.80518),
        (8.267, d4, None),
        (0.0, 0.5, None),  # 5
        (13.292, 1.6, 1.73077),
        (-12.248, 0.95, None),
        (-4.673, 0.6, 1.76182),
        (23.052, 2.0, 1.7725),
        (-5.042, d10, None),  # 10
        (19.454, 1.6, 1.60311),
        (-1267.56, d12, None),
        (0.0, 2.8, 1.51633),
        (0.0, d14, None),  # 14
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
