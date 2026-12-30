"""Zoom lens, 22 elements, 8.75 to 127 mm, f/1.72 to 2.21. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.44  # no value depends on it

POSITIONS = {  # d8, d17, d20
    1: (0.6743, 39.2815, 7.9358),
    2: (30.2148, 5.6739, 12.0029),
    3: (39.6414, 3.8561, 4.3941),
}

ASPHERES = {  # surface: K, A4, A6, A8
    14: (0.0, -3.8757e-05, -1.6642e-08, -7.2796e-10),
}  # fmt: skip


def rows(d8, d17, d20):
    """Surfaces 1 to 40: radius (0 is flat), thickness, index."""
    return [
        (277.729, 1.7, 1.80518),  # 1
        (76.574, 3.93, None),
        (108.051, 10.15, 1.43875),
        (-212.484, 7.75, None),
        (69.891, 9.65, 1.59319),  # 5
        (-1236.773, 0.1, None),
        (48.906, 7.35, 1.59319),
        (144.644, d8, None),
        (199.542, 0.9, 1.90265),
        (12.236, 5.15, None),  # 10
        (-34.379, 2.1, 1.86074),
        (-19.621, 0.9, 1.7481),
        (32.672, 0.25, 1.49521),
        (32.672, 0.1, None),
        (26.707, 6.2, 1.6175),  # 15
        (-12.2, 1.0, 1.84042),
        (-33.74, d17, None),
        (-25.963, 0.9, 1.80411),
        (45.823, 2.45, 1.86074),
        (-222.186, d20, None),  # 20
        (-65.33, 2.65, 1.4645),
        (-31.045, 0.1, None),
        (63.336, 3.85, 1.4645),
        (-120.217, 0.1, None),
        (56.003, 7.55, 1.4645),  # 25
        (-35.53, 1.7, 1.84042),
        (-82.313, 35.63, None),
        (36.469, 6.4, 1.4645),
        (-55.715, 0.7, None),
        (-78.614, 1.5, 1.86994),  # 30
        (27.358, 7.2, 1.4645),
        (-51.893, 0.1, None),
        (208.934, 5.3, 1.51454),
        (-27.295, 1.5, 1.86994),
        (-83.523, 0.1, None),  # 35
        (29.518, 4.6, 1.4645),
        (-907.539, 10.0, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.5168),
        (0.0, 1.32, None),  # 40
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
