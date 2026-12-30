"""Zoom lens, 16 elements, 27.483 to 77.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d14, d20, d27
    1: (1e10, 53.167, 7.339, 5.227, 15.835, 39.709),
    2: (1e10, 25.058, 10.448, 13.372, 11.083, 45.976),
    3: (1e10, 2.215, 7.339, 33.887, 3.033, 58.847),
    4: (402.423, 57.865, 2.641, 5.227, 15.835, 39.7085),
    5: (417.763, 29.985, 5.521, 13.372, 11.083, 45.97545),
    6: (418.38, 8.081, 1.473, 33.887, 3.033, 58.84449),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0842, 7.1296e-08, -3.0702e-10, 5.0743e-13, -1.5016e-16),
    17: (-4.946, -3.5252e-06, 9.6494e-09, -7.6024e-11, 1.7602e-13),
}  # fmt: skip


def rows(d6, d10, d14, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (79.821, 2.3, 1.603),  # 1
        (38.043, 12.0, None),
        (-231.495, 2.0, 1.6516),
        (40.839, 1.0, None),
        (47.012, 4.4, 1.86074),  # 5
        (73.319, d6, None),
        (65.035, 1.6, 1.86074),
        (38.333, 8.6, 1.5168),
        (-70.833, 1.6, 1.80458),
        (-93.025, d10, None),  # 10
        (86.878, 3.6, 1.62041),
        (248.983, 0.1, None),
        (56.519, 6.0, 1.6968),
        (-9584.425, d14, None),
        (-59.348, 2.2, 1.90265),  # 15
        (-47.283, 1.4, 1.5168),
        (97.556, 2.5, None),
        (-85.325, 1.4, 1.49782),
        (35.214, 2.6, 1.80458),
        (127.209, d20, None),  # 20
        (559.371, 1.4, 1.86074),
        (40.585, 7.3, 1.49782),
        (-45.943, 0.1, None),
        (61.51, 7.0, 1.67025),
        (-88.316, 5.2, None),  # 25
        (-32.632, 2.0, 1.80454),
        (-49.129, d27, None),  # 27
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
