"""Zoom lens, 12 elements, 5.18 to 49.46 mm, f/1.45 to 1.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.26  # no value depends on it

POSITIONS = {  # d7, d12, d15, d23, d25
    1: (0.65, 28.89, 6.7, 0.0, 7.998576),
    2: (22.98, 6.56, 3.81, 2.9, 7.999412),
    3: (28.34, 1.19, 6.52, 0.18, 8.009702),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (-0.018419, -0.0001218316, -1.957565e-06, -7.637551e-09, -1.069077e-09),
    15: (0.0014184, -0.0001074279, -9.034067e-07, -4.730818e-08, -2.125315e-10),
    22: (-0.0806646, 6.854133e-06, 6.563995e-08, 0.0, 0.0),
    23: (-0.0166604, -6.678519e-05, -8.487965e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d12, d15, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (-8125.1, 1.35, 1.834),  # 1
        (33.61, 8.33, 1.43875),
        (-57.37, 0.12, None),
        (32.9, 4.87, 1.62041),
        (253.37, 0.2, None),  # 5
        (49.83, 2.59, 1.51742),
        (338.71, d7, None),
        (-383.86, 0.8, 1.834),
        (9.1, 3.4, None),
        (-23.1, 0.85, 1.51823),  # 10
        (10.83, 3.08, 1.84666),
        (67.39, d12, None),
        (0.0, 0.8, None),
        (33.16, 1.86, 1.6935),
        (-754.63, d15, None),  # 15
        (14.62, 4.2, 1.58913),
        (-63.93, 2.74, None),
        (-54.28, 0.99, 1.80518),
        (10.6, 0.94, None),
        (31.13, 2.36, 1.62041),  # 20
        (-19.88, 0.75, None),
        (13.55, 4.21, 1.5725),
        (-85.54, d23, None),
        (0.0, 4.0, 1.51633),
        (0.0, d25, None),  # 25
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
