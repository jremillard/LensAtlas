"""Zoom lens, 15 elements, 28.8 to 194 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d14, d20, d28
    1: (1.5, 7.5535, 44.941, 21.9616, 50.2372),
    2: (27.0469, 10.8417, 18.4841, 8.7679, 76.9262),
    3: (48.747, 11.4417, 7.5263, 3.8265, 89.3996),
    4: (57.2784, 12.0417, 1.75, 1.7958, 91.2335),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (6.3794, 3.85273e-07, -1.17922e-09, 2.51899e-12, -1.71315e-15),
    21: (10.0, -4.22179e-06, -7.52773e-10, -5.36928e-13, -2.80474e-15),
}  # fmt: skip


def rows(d6, d11, d14, d20, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (132.3062, 1.5, 1.84666),  # 1
        (79.2121, 1.0, None),
        (78.3091, 11.2, 1.60309),
        (-532.8922, 0.1, None),
        (73.5167, 4.3, 1.6516),  # 5
        (126.0337, d6, None),
        (193.2957, 1.2, 1.7725),
        (30.4799, 7.95, None),
        (-225.6733, 0.9, 1.7725),
        (58.5416, 3.9, 1.84666),  # 10
        (0.0, d11, None),
        (-44.9319, 1.0, 1.6228),
        (52.8818, 3.25, 1.84666),
        (227.8615, d14, None),
        (0.0, 0.7, None),  # 15
        (88.1418, 3.3, 1.59319),
        (-578.8843, 0.1, None),
        (49.4409, 8.65, 1.49782),
        (-52.6791, 1.0, 1.835),
        (1988.2645, d20, None),  # 20
        (406.5779, 4.0, 1.6968),
        (-92.0325, 0.1, None),
        (67.905, 13.0, 1.6516),
        (-50.351, 0.1, None),
        (-76.7669, 7.0, 1.834),  # 25
        (43.6883, 7.0, None),
        (930.6501, 4.65, 1.62041),
        (-56.3613, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
