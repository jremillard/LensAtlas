"""Zoom lens, 11 elements, 3.01 to 69.068 mm, f/1.688 to 3.373. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d18
    1: (0.7, 21.74, 8.12, 2.0, 3.077639),
    2: (16.949, 5.491, 2.055, 8.065, 3.051917),
    3: (20.341, 2.099, 8.12, 2.0, 3.043815),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-11.8458, -0.00222011, 0.000132305, -1.26272e-05, 5.3808e-07),
    11: (0.72114, -0.00012199, 3.28842e-07, 3.36737e-07, -1.10588e-08),
    13: (30.05691, 0.000472068, 1.40761e-05, 8.39921e-07, -7.60437e-09),
    14: (-0.04235, 8.017e-05, 3.49848e-05, 4.26612e-07, -4.73729e-08),
    16: (263.254, 0.000407337, 8.48037e-05, -6.68023e-07, -1.49323e-07),
}  # fmt: skip


def rows(d5, d10, d13, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (37.65, 0.8, 1.80518),  # 1
        (20.21, 5.05, 1.58913),
        (-234.89, 0.15, None),
        (18.83, 2.75, 1.60311),
        (50.63, d5, None),  # 5
        (50.63, 0.6, 1.805),
        (4.37, 2.71, None),
        (-8.55, 0.8, 1.60602),
        (5.48, 2.2, 1.80518),
        (72.19, d10, None),  # 10
        (8.11, 3.7, 1.60602),
        (-13.22, 0.6, 1.58387),
        (42.4, d13, None),
        (6.9, 0.6, 1.58387),
        (3.89, 2.7, 1.49178),  # 15
        (100.22, d16, None),
        (0.0, 2.8, 1.51633),
        (0.0, d18, None),  # 18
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
