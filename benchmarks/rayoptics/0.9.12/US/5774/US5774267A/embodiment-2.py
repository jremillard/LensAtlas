"""Zoom lens, 16 elements, 27.517 to 77.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d10, d14, d20, d27
    1: (1e10, 51.82, 12.167, 5.392, 15.16, 40.245),
    2: (1e10, 24.27, 9.167, 13.537, 11.01, 46.214),
    3: (1e10, 1.164, 7.058, 34.052, 2.76, 59.246),
    4: (398.916, 56.566, 7.421, 5.392, 15.16, 40.24474),
    5: (419.501, 29.183, 4.254, 13.537, 11.01, 46.214),
    6: (419.419, 7.031, 1.192, 34.052, 2.76, 59.24487),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.0842, 4.7358e-08, -4.6171e-10, 7.2146e-13, -2.0611e-16),
    17: (-4.946, -2.9044e-06, 1.166e-08, -8.3609e-11, 1.906e-13),
}  # fmt: skip


def rows(d6, d10, d14, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (91.747, 2.3, 1.603),  # 1
        (37.527, 12.0, None),
        (-224.843, 2.0, 1.6516),
        (41.321, 1.0, None),
        (47.809, 4.4, 1.86074),  # 5
        (83.643, d6, None),
        (63.547, 1.6, 1.86074),
        (36.989, 8.6, 1.5168),
        (-66.654, 1.6, 1.80458),
        (-90.269, d10, None),  # 10
        (109.63, 3.6, 1.62041),
        (346.358, 0.1, None),
        (54.788, 6.0, 1.6968),
        (-1471.913, d14, None),
        (-62.686, 2.2, 1.90265),  # 15
        (-48.003, 1.4, 1.5168),
        (88.52, 2.5, None),
        (-78.612, 1.4, 1.49782),
        (33.201, 2.6, 1.80458),
        (123.9, d20, None),  # 20
        (413.396, 1.4, 1.86074),
        (37.162, 7.3, 1.49782),
        (-50.367, 0.1, None),
        (63.743, 7.0, 1.67025),
        (-70.907, 5.2, None),  # 25
        (-33.164, 2.0, 1.80454),
        (-51.045, d27, None),  # 27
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
