"""Zoom lens, 8 elements, 3.293 to 9.524 mm, f/2.31 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.16  # no value depends on it

POSITIONS = {  # d6, d14
    1: (12.14, 0.75),
    2: (4.96, 4.32),
    3: (0.75, 10.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -0.000428951, -1.40724e-06, 9.12064e-13, -1.28146e-10),
    8: (0.0, -0.000235699, -4.89159e-06, 1.5442e-06, -1.27205e-07),
    15: (0.0, -0.000939428, 5.60401e-05, -4.51224e-06, 1.2859e-07),
}  # fmt: skip


def rows(d6, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (55.12, 0.83, 1.6968),  # 1
        (10.332, 3.0, None),
        (-965.135, 0.72, 1.816),
        (6.176, 2.35, None),
        (11.134, 1.54, 1.80518),  # 5
        (66.559, d6, None),
        (0.0, 0.31, None),
        (17.836, 1.25, 1.60311),
        (-12.214, 0.38, None),
        (4.809, 3.48, 1.61272),  # 10
        (-10.031, 0.38, 1.72825),
        (3.365, 2.07, None),
        (35.376, 1.24, 1.51633),
        (-13.694, d14, None),
        (14.404, 1.73, 1.56384),  # 15
        (-11.239, 3.16, None),  # 16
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
