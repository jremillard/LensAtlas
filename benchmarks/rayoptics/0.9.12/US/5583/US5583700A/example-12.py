"""Zoom lens, 25 elements, 12.2 to 223.46 mm, f/1.6 to 7.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 31
EPD = 0.61  # no value depends on it

POSITIONS = {  # d16, d23, d30, d47
    1: (1.69, 171.63, 2.0, 8.590814),
    2: (47.69, 116.4, 11.24, 8.590563),
    3: (74.09, 79.82, 21.41, 8.595985),
    4: (108.72, 17.81, 48.8, 8.616734),
    5: (113.29, 1.12, 60.92, 8.63703),
}

ASPHERES = {  # surface: K, A6, A8, A10
    17: (0.0, -6.22e-11, 1.5e-13, -7.48e-17),
}  # fmt: skip


def rows(d16, d23, d30, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (2455.41, 5.4, 1.69979),  # 1
        (271.91, 28.94, None),
        (-267.58, 3.009, 1.69979),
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
        (1110.01, 8.9, 1.48915),
        (-82.86, 0.3, None),  # 25
        (325.37, 12.18, 1.64254),
        (-71.86, 2.4, 1.81265),
        (-222.32, 0.3, None),
        (84.97, 9.95, 1.48915),
        (-1089.44, d30, None),  # 30
        (0.0, 5.46, None),
        (-50.2, 1.4, 1.65425),
        (40.78, 4.55, 1.70443),
        (70.6, 9.57, None),
        (-39.52, 1.5, 1.64254),  # 35
        (-1029.62, 9.38, 1.69417),
        (-37.67, 34.0, None),
        (69.8, 12.39, 1.48915),
        (-90.33, 0.2, None),
        (-496.87, 2.0, 1.81265),  # 40
        (56.71, 2.73, None),
        (111.78, 7.91, 1.48915),
        (-75.35, 1.1, None),
        (54.78, 8.11, 1.48915),
        (2543.16, 8.3, None),  # 45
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
