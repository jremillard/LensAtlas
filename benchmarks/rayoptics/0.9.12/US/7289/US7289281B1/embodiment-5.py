"""Zoom projection lens, 13 elements, 21.13 to 31.31 mm, f/2.05 to 2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d17, d23, d27
    1: (25.32, 5.27, 11.62, 0.6, 9.165051),
    2: (1.93, 14.05, 5.38, 21.45, 9.150134),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.866, 5.002e-06, -2.162e-09, -1.963e-11, 4.982e-14, -4.23e-17),
    4: (0.0, 5.07e-07, -4.014e-09, -5.19e-11, 1.253e-13, -1.39e-16),
    22: (0.0, -1.556e-05, 1.796e-10, -1.64e-10, 4.447e-13, -4.266e-16),
    23: (16.63, -5.252e-06, 3.578e-09, -1.034e-10, 2.675e-13, -1.308e-16),
}  # fmt: skip


def rows(d8, d14, d17, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (77.68, 2.55, 1.67003),  # 1
        (26.87, 6.95, None),
        (58.9, 4.0, 1.52996),
        (28.21, 14.39, None),
        (-41.16, 1.9, 1.48749),  # 5
        (70.17, 4.61, None),
        (114.57, 5.9, 1.834),
        (-87.63, d8, None),
        (58.84, 7.68, 1.834),
        (-61.52, 1.55, 1.84666),  # 10
        (-580.42, 21.32, None),
        (63.34, 2.83, 1.51742),
        (-1146.18, 2.0, None),
        (0.0, d14, None),
        (43.46, 4.09, 1.49699),  # 15
        (-24.99, 1.0, 1.60342),
        (34.61, d17, None),
        (-26.07, 1.25, 1.84666),
        (-348.51, 1.21, None),
        (77.86, 9.77, 1.49699),  # 20
        (-27.01, 0.15, None),
        (1560.18, 4.0, 1.52996),
        (-90.84, d23, None),
        (98.42, 5.04, 1.80518),
        (-108.52, 2.0, None),  # 25
        (0.0, 29.6, 1.51633),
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
