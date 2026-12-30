"""Zoom lens, 25 elements, 12.5 to 212.5 mm, f/1.6 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 30
EPD = 0.62  # no value depends on it

POSITIONS = {  # d15, d22, d29, d46
    1: (3.56, 171.13, 2.25, 8.593136),
    2: (40.61, 127.29, 9.05, 8.590124),
    3: (74.13, 82.45, 20.37, 8.591131),
    4: (109.36, 15.12, 52.47, 8.614526),
    5: (113.13, 3.99, 59.82, 8.633015),
}

ASPHERES = {  # surface: K, A6, A8, A10
    25: (0.0, 2.534e-15, -3.133e-16, 1.845e-18),
}  # fmt: skip


def rows(d15, d22, d29, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, index."""
    return [
        (671.0, 5.4, 1.69979),  # 1
        (231.23, 29.79, None),
        (-209.21, 5.009, 1.64254),
        (217.15, 0.26, None),
        (215.45, 14.51, 1.76168),  # 5
        (1673.8, 1.84, None),
        (722.69, 14.642, 1.62287),
        (-239.18, 0.3, None),
        (2027.35, 4.5, 1.81265),
        (152.6, 20.85, 1.48915),  # 10
        (-370.46, 0.3, None),
        (205.51, 14.77, 1.48915),
        (-1091.03, 0.3, None),
        (140.5, 14.37, 1.62287),
        (648.1, d15, None),  # 15
        (88.91, 2.4, 1.77621),
        (41.36, 8.2, None),
        (-1709.46, 2.2, 1.77621),
        (82.4, 12.42, None),
        (-48.13, 2.2, 1.77621),  # 20
        (447.27, 6.43, 1.93306),
        (-100.96, d22, None),
        (-3606.86, 8.89, 1.48915),
        (-82.7, 0.3, None),
        (254.65, 12.52, 1.64254),  # 25
        (-74.51, 2.4, 1.81265),
        (-246.12, 0.3, None),
        (84.85, 10.17, 1.48915),
        (-664.23, d29, None),
        (0.0, 5.46, None),  # 30
        (-51.38, 1.4, 1.65425),
        (37.53, 4.98, 1.70443),
        (69.05, 9.57, None),
        (-42.16, 1.5, 1.64254),
        (-1192.59, 8.28, 1.69417),  # 35
        (-38.86, 33.68, None),
        (170.41, 12.03, 1.48915),
        (-42.17, 2.2, 1.76168),
        (-54.88, 0.2, None),
        (322.72, 1.9, 1.76168),  # 40
        (40.32, 11.53, 1.51356),
        (-298.39, 1.1, None),
        (59.05, 5.64, 1.48915),
        (3002.98, 8.3, None),
        (0.0, 69.2, 1.51825),  # 45
        (0.0, d46, None),  # 46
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
