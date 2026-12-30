"""Zoom lens, 4 elements, 5.7 to 10.5 mm, f/2.84 to 3.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.28  # no value depends on it

POSITIONS = {  # d4, d9
    1: (5.79, 3.55),
    2: (3.28, 4.78),
    3: (1.2, 6.67),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 0.00728875, -0.000316079, 5.5924e-06),
    2: (0.0, 0.00608993, 0.00079222, -3.77695e-05),
    3: (0.0, -0.00825212, 0.00105654, -5.98956e-05),
    4: (0.0, -0.00812513, 0.000744821, -4.70205e-05),
    6: (0.0, -0.000556006, 3.61032e-05, -1.57815e-05),
    7: (0.0, 0.00256154, -0.000593015, 8.21499e-05),
    8: (0.0, -0.0161498, 0.000262229, 0.0001117),
    9: (0.0, -0.0133711, 0.00183066, 0.000180922),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-12.193, 1.2, 1.788),  # 1
        (10.585, 1.14, None),
        (6.202, 0.84, 1.84666),
        (7.845, d4, None),
        (0.0, 0.8, None),  # 5
        (3.456, 3.1, 1.6935),
        (-5.866, 0.0, None),
        (59.892, 0.8, 1.80518),
        (3.4, d9, None),
        (0.0, 1.44, 1.54771),  # 10
        (0.0, 0.8, None),
        (0.0, 0.8, 1.51633),
        (0.0, 1.0, None),  # 13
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
