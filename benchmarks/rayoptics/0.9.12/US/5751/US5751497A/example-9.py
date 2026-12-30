"""Zoom lens, 25 elements, 12.2 to 223.46 mm, f/1.6 to 2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 31
EPD = 0.61  # no value depends on it

POSITIONS = {  # d16, d23, d30, d47
    1: (1.69, 171.63, 2.0, 8.593671),
    2: (47.69, 116.4, 11.24, 8.589659),
    3: (74.09, 79.82, 21.41, 8.58954),
    4: (108.72, 17.81, 48.8, 8.590104),
    5: (113.29, 1.12, 60.92, 8.599518),
}

ASPHERES = {  # surface: K, A6, A8
    29: (0.0, 8e-12, -7.88e-16),
}  # fmt: skip


def rows(d16, d23, d30, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (2455.41, 5.4, 1.69979),  # 1
        (271.91, 28.94, None),
        (-267.58, 3.0, 1.69979),
        (-2503.19, 1.98, None),
        (9738.25, 3.0, 1.64254),  # 5
        (224.83, 14.59, 1.76168),
        (1879.7, 1.84, None),
        (1282.45, 13.52, 1.62286),
        (-242.57, 0.3, None),
        (1074.61, 4.5, 1.81265),  # 10
        (150.07, 20.8, 1.48915),
        (-401.9, 0.3, None),
        (160.26, 16.1, 1.48915),
        (45982.91, 0.3, None),
        (148.13, 12.92, 1.62286),  # 15
        (512.54, d16, None),
        (95.44, 2.4, 1.77621),
        (42.25, 9.16, None),
        (-1689.53, 2.2, 1.77621),
        (84.69, 11.71, None),  # 20
        (-46.36, 2.2, 1.77621),
        (779.13, 5.58, 1.93306),
        (-92.6, d23, None),
        (1110.01, 8.99, 1.48915),
        (-82.86, 0.3, None),  # 25
        (325.37, 12.18, 1.64254),
        (-71.86, 2.4, 1.81265),
        (-222.32, 0.3, None),
        (84.97, 9.95, 1.48915),
        (-1089.44, d30, None),  # 30
        (0.0, 5.46, None),
        (-50.46, 1.4, 1.65425),
        (40.07, 5.03, 1.70443),
        (68.8, 9.57, None),
        (-39.21, 1.5, 1.64254),  # 35
        (-900.35, 9.72, 1.69417),
        (-37.65, 34.0, None),
        (70.67, 12.47, 1.48915),
        (-90.22, 0.2, None),
        (-501.75, 2.0, 1.81265),  # 40
        (57.28, 2.7, None),
        (110.58, 8.02, 1.48915),
        (-75.94, 1.1, None),
        (54.3, 9.15, 1.48915),
        (1174.57, 8.3, None),  # 45
        (0.0, 69.2, 1.51825),
        (0.0, d47, None),  # 47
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
                coefs=[0.0, 0.0, *terms],  # starts with r^2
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
