"""Zoom lens, 14 elements, 4.71 to 96.57 mm, f/1.66 to 3.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d14, d19, d27
    1: (0.85, 21.93, 6.99, 8.61),
    2: (21.68, 1.1, 13.08, 2.52),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    13: (0.0296041, -0.0044770881, 4.1896391e-05, 2.6392101e-05, 3.9707003e-06, -1.0550434e-07, -1.9904776e-07, -2.8799774e-08, 6.5044296e-09),
    14: (-0.0072175, -0.0048457145, 3.5878877e-05, 1.4187558e-06, -6.9808134e-07, 5.4783897e-08, -1.5365775e-08, -2.4574665e-08, 2.6124469e-09),
    16: (-0.2708769, 0.00021082226, -7.7901859e-05, -1.6982741e-06, 2.3020999e-06, 7.6338633e-08, -5.8937336e-08, -1.1121252e-08, 1.7767059e-09),
    17: (0.0222643, 0.00066863847, -0.00013944848, 1.8358496e-05, 2.9022377e-06, -8.1237667e-08, -1.1071405e-07, -1.3910687e-08, 3.2297493e-09),
    26: (-0.0029347, -6.3083461e-05, -0.0001995286, -1.0490868e-05, 9.2735485e-08, -2.5789168e-07, -1.2703565e-07, -2.219092e-08, 5.2989623e-09),
    27: (-0.0008404, -0.00054110995, 2.9639209e-05, -1.4955662e-05, -3.8451971e-06, -5.1700888e-07, -1.8886983e-08, 3.0383883e-09, 1.5793514e-09),
}  # fmt: skip


def rows(d7, d14, d19, d27):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (43.7973, 1.4, 1.92286),  # 1
        (27.9104, 6.01, 1.497),
        (185.1326, 0.1, None),
        (31.7767, 3.65, 1.713),
        (82.3261, 0.1, None),  # 5
        (33.138, 3.0, 1.79952),
        (66.6688, d7, None),
        (65.2429, 0.7, 1.90366),
        (6.2538, 3.4, None),
        (-31.9124, 0.69, 1.883),  # 10
        (9.4922, 3.7, 1.92286),
        (-45.4778, 0.3, None),
        (32.4273, 0.9, 1.56865),
        (14.8889, d14, None),
        (0.0, 1.0, None),  # 15
        (8.6327, 3.6, 1.80348),
        (-292.7038, 0.1, None),
        (45.3427, 0.64, 1.834),
        (7.6903, d19, None),
        (13.6961, 4.0, 1.497),  # 20
        (-13.6403, 0.4, None),
        (-12.1875, 0.73, 1.92286),
        (-57.6674, 0.1, None),
        (157.4965, 2.6, 1.83481),
        (-19.4587, 0.1, None),  # 25
        (65.3361, 1.5, 1.50957),
        (-56.1034, d27, None),
        (0.0, 1.61, 1.5168),
        (0.0, 1.36, None),
        (0.0, 0.32, 1.5168),  # 30
        (0.0, 1.26, None),  # 31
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
