"""Zoom lens, 26 elements, 5 to 50 mm, f/1.8 to 2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 30
EPD = 0.25  # no value depends on it

POSITIONS = {  # d17, d26, d29, d50
    1: (1.41, 35.15, 6.5, 5.434009),
    2: (15.83, 18.02, 9.21, 5.440261),
    3: (22.34, 10.54, 10.18, 5.433923),
    4: (36.08, 2.22, 4.77, 5.433915),
    5: (38.12, 4.6, 0.34, 5.440678),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6889, 1.048e-06, -2.443e-10, 2.587e-14, 1.308e-17),
    14: (-0.7162, -6.679e-07, -7.682e-11, 1.592e-14, 1.974e-17),
}  # fmt: skip


def rows(d17, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (223.12, 2.5, 1.77621),  # 1
        (32.721, 17.51, None),
        (307.019, 2.0, 1.64254),
        (58.637, 12.14, None),
        (-117.978, 2.0, 1.73234),  # 5
        (323.264, 0.2, None),
        (99.804, 10.6, 1.81265),
        (-99.471, 1.23, None),
        (764.85, 5.85, 1.6052),
        (-107.956, 10.03, None),  # 10
        (-183.296, 2.0, 1.81265),
        (44.268, 11.85, 1.49845),
        (-129.536, 0.2, None),
        (56.193, 12.23, 1.6052),
        (-74.942, 0.2, None),  # 15
        (76.096, 3.28, 1.73234),
        (153.907, d17, None),
        (47.543, 0.8, 1.82017),
        (14.298, 5.08, None),
        (-111.59, 4.16, 1.79191),  # 20
        (-15.301, 0.8, 1.77621),
        (34.402, 2.36, None),
        (22.669, 2.82, 1.5343),
        (82.604, 3.67, None),
        (-19.565, 0.8, 1.77621),  # 25
        (-24.777, d26, None),
        (-29.054, 0.8, 1.77621),
        (83.998, 2.24, 1.85501),
        (-154.668, d29, None),
        (0.0, 1.2, None),  # 30
        (708.694, 3.78, 1.51825),
        (-41.225, 0.15, None),
        (105.514, 3.29, 1.50349),
        (-85.642, 0.15, None),
        (47.793, 6.28, 1.52032),  # 35
        (-37.452, 1.2, 1.82017),
        (-8111.628, 30.0, None),
        (-198.821, 2.87, 1.48915),
        (-49.349, 0.15, None),
        (309.211, 1.2, 1.88814),  # 40
        (17.322, 6.85, 1.51825),
        (-97.664, 0.15, None),
        (45.885, 7.13, 1.50349),
        (-20.309, 1.2, 1.88815),
        (-1089.825, 0.15, None),  # 45
        (76.488, 5.92, 1.66152),
        (-26.585, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d50, None),  # 50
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
