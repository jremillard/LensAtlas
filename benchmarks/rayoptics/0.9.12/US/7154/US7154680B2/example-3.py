"""Zoom lens, 11 elements, 6.46 to 31 mm, f/3.57 to 4.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.32  # no value depends on it

POSITIONS = {  # d6, d11, d14, d19, d23
    1: (1.0, 6.69, 10.54, 9.83, 1.8),
    2: (8.55, 3.81, 4.01, 6.66, 6.83),
    3: (16.21, 1.0, 1.0, 7.54, 4.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (2.936, 3.24925e-05, 4.62074e-09, 1.55496e-09, -7.19302e-11),
    8: (-0.67, -0.000237774, 7.13029e-07, -2.82712e-07, 1.56507e-08),
    15: (-0.413, -4.12802e-05, -2.89356e-07, -2.10358e-07, 0.0),
    16: (0.0, 0.000111835, -1.08237e-06, -3.07602e-07, 3.63304e-09),
}  # fmt: skip


def rows(d6, d11, d14, d19, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (78.483, 1.0, 1.84666),  # 1
        (18.069, 1.8, None),
        (0.0, 9.0, 1.834),
        (0.0, 0.1, None),
        (31.063, 2.8, 1.72916),  # 5
        (-17.895, d6, None),
        (-18.058, 0.8, 1.8061),
        (5.817, 0.81, None),
        (11.223, 0.97, 1.497),
        (7.232, 1.6, 1.84666),  # 10
        (14.472, d11, None),
        (0.0, 0.5, None),
        (14.817, 1.29, 1.84666),
        (30.226, d14, None),
        (9.698, 2.16, 1.58313),  # 15
        (-23.279, 0.81, None),
        (20.426, 1.87, 1.497),
        (-14.642, 1.0, 1.80518),
        (21.707, d19, None),
        (12.713, 2.37, 1.497),  # 20
        (-11.49, 0.5, None),
        (-7.663, 0.95, 1.804),
        (-20.161, d23, None),
        (0.0, 0.76, 1.54771),
        (0.0, 0.55, None),  # 25
        (0.0, 0.5, 1.51633),
        (0.0, 1.0, None),  # 27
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
