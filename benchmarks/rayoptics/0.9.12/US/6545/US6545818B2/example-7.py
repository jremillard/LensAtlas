"""Zoom lens, 28 elements, 6.7 to 99.83 mm, f/1.6 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 35
EPD = 0.34  # no value depends on it

POSITIONS = {  # d20, d27, d34, d51
    1: (0.99, 110.87, 2.05, 5.530297),
    2: (48.99, 48.6, 16.32, 5.541999),
    3: (70.65, 3.0, 40.25, 5.676507),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 5.80597e-10, -3.01423e-12, 2.30853e-15, -1.03673e-18),
    19: (0.0, -4.73826e-08, -2.70381e-11, 5.63344e-15, -5.94302e-18),
}  # fmt: skip


def rows(d20, d27, d34, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (359.279, 3.5, 1.69979),  # 1
        (64.222, 34.8, None),
        (-311.272, 3.0, 1.77621),
        (229.826, 0.1, None),
        (165.334, 12.11, 1.81265),  # 5
        (-32946.945, 1.24, None),
        (2079.461, 9.6, 1.67279),
        (-231.37, 0.2, None),
        (783.531, 11.43, 1.67279),
        (-192.022, 0.2, None),  # 10
        (-1063.799, 2.5, 1.77621),
        (88.548, 12.33, 1.49845),
        (505.152, 16.03, None),
        (177.316, 2.5, 1.93306),
        (120.38, 10.0, 1.49845),  # 15
        (-909.289, 0.2, None),
        (121.736, 16.29, 1.43496),
        (-128.379, 0.2, None),
        (101.219, 5.1, 1.49845),
        (191.15, d20, None),  # 20
        (66.911, 1.65, 1.77621),
        (34.526, 8.98, None),
        (-92.615, 1.51, 1.77621),
        (58.67, 6.94, None),
        (-37.964, 1.51, 1.77621),  # 25
        (936.997, 4.51, 1.93306),
        (-66.329, d27, None),
        (-535.129, 6.13, 1.48915),
        (-50.925, 0.21, None),
        (263.617, 8.55, 1.64254),  # 30
        (-47.422, 1.65, 1.81265),
        (-147.421, 0.21, None),
        (53.95, 7.03, 1.48915),
        (-646.25, d34, None),
        (0.0, 4.1, None),  # 35
        (-34.543, 0.96, 1.65425),
        (24.781, 3.36, 1.70443),
        (49.325, 6.58, None),
        (-29.978, 1.03, 1.64254),
        (-2416.741, 6.0, 1.69417),  # 40
        (-27.453, 23.38, None),
        (99.05, 8.48, 1.48915),
        (-29.816, 1.51, 1.76168),
        (-39.221, 0.14, None),
        (107.374, 1.31, 1.76168),  # 45
        (26.079, 6.72, 1.51678),
        (-5370.786, 0.76, None),
        (46.949, 3.99, 1.48915),
        (0.0, 5.7, None),
        (0.0, 47.57, 1.51825),  # 50
        (0.0, d51, None),  # 51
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
