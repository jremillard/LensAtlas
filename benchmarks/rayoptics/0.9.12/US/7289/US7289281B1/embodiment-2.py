"""Zoom projection lens, 14 elements, 19.43 to 32.07 mm, f/1.75 to 2.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.97  # no value depends on it

POSITIONS = {  # d8, d11, d13, d15, d23, d27
    1: (20.5, 2.5, 32.34, 7.37, 0.6, 11.80008),
    2: (1.28, 0.7, 10.15, 30.93, 20.25, 11.79528),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.084e-05, -4.667e-08, 1.052e-10, -1.207e-13, 8.556e-17),
    4: (0.0, 1.627e-05, -5.403e-08, 1.085e-10, -1.095e-13, 1.462e-16),
    20: (0.0, -3.638e-05, -1.04e-08, 2.92e-10, -1.776e-12, 3.593e-15),
    21: (0.0, -3.099e-05, 8.851e-09, 1.54e-11, -1.845e-13, 3.928e-17),
}  # fmt: skip


def rows(d8, d11, d13, d15, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (74.37, 2.8, 1.51633),  # 1
        (26.56, 7.4, None),
        (120.94, 4.0, 1.52996),
        (29.91, 15.16, None),
        (-31.02, 1.9, 1.48749),  # 5
        (157.67, 2.8, None),
        (-119.73, 3.92, 1.68893),
        (-49.04, d8, None),
        (186.25, 7.5, 1.834),
        (-43.03, 2.1, 1.80518),  # 10
        (-168.59, d11, None),
        (45.01, 4.65, 1.60342),
        (290.13, d13, None),
        (64.36, 2.63, 1.49699),
        (-487.26, d15, None),  # 15
        (-80.3, 3.34, 1.48749),
        (-20.09, 1.2, 1.80518),
        (22.38, 5.72, 1.48749),
        (-60.02, 4.09, None),
        (-1000.0, 3.0, 1.52996),  # 20
        (-979.34, 0.15, None),
        (-884.68, 7.3, 1.68893),
        (-31.5, d23, None),
        (278.0, 3.8, 1.80518),
        (-96.79, 2.0, None),  # 25
        (0.0, 31.34, 1.51633),
        (0.0, d27, None),  # 27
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
print(json.dumps(out))
