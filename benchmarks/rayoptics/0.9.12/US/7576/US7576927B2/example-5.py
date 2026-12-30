"""Zoom lens, 8 elements, 6.62 to 31.88 mm, f/4.1 to 6.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.33  # no value depends on it

POSITIONS = {  # d2, d6, d13, d15
    1: (1.04, 15.8, 3.92, 3.74),
    2: (6.24, 8.01, 7.88, 5.46),
    3: (12.0, 1.36, 12.77, 8.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (6.836, 8.15281e-06, -1.47223e-06, 2.05529e-08, 1.31207e-10),
    2: (-22.648, -3.68065e-06, -1.28031e-06, 3.96618e-08, 0.0),
    3: (-9.348, 0.000419891, -1.19422e-05, 1.64306e-08, 1.95331e-09),
    4: (-0.172, 0.000574177, 7.70995e-06, -1.11839e-06, 1.27634e-08),
    8: (-0.195, -0.000452234, 7.3248e-05, -1.55941e-05, 1.19063e-06),
}  # fmt: skip


def rows(d2, d6, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (29.89, 3.07, 1.497),  # 1
        (-32.954, d2, None),
        (-12.063, 0.68, 1.8061),
        (7.786, 1.27, None),
        (11.814, 1.84, 1.92286),  # 5
        (31.303, d6, None),
        (0.0, -0.2, None),
        (6.546, 1.32, 1.6935),
        (-46.365, 0.66, None),
        (5.092, 1.95, 1.51965),  # 10
        (25.457, 0.01, 1.56384),
        (25.457, 0.5, 1.84666),
        (3.437, d13, None),
        (12.463, 2.47, 1.64663),
        (-63.925, d15, None),  # 15
        (0.0, 0.81, 1.54771),
        (0.0, 0.57, None),
        (0.0, 0.47, 1.51633),
        (0.0, 0.59, None),  # 19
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
