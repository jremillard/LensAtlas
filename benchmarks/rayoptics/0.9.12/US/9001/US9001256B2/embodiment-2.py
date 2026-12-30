"""Zoom lens, 26 elements, 8.2 to 164 mm, f/1.8 to 2.73. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.41  # no value depends on it

POSITIONS = {  # d18, d27, d30
    1: (1.12, 54.58, 4.4),
    2: (39.54, 10.87, 9.7),
    3: (52.16, 7.31, 0.64),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    19: (-111.918, -1.42246e-05, 1.90965e-05, -1.78591e-06, 1.18391e-07, 1.54986e-09, -7.70463e-10, 7.21174e-11, -6.40314e-12, 3.4523e-13, -6.79949e-15),
}  # fmt: skip


def rows(d18, d27, d30):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-593.477, 3.6, 1.816),  # 1
        (113.042, 1.78, None),
        (131.521, 8.7, 1.7552),
        (904.592, 8.19, None),
        (-147.766, 3.3, 1.6968),  # 5
        (2179.105, 1.0, None),
        (1791.356, 9.17, 1.59522),
        (-132.513, 0.18, None),
        (-7084.822, 3.2, 1.80518),
        (124.505, 0.2, None),  # 10
        (126.663, 12.97, 1.497),
        (-176.813, 13.54, None),
        (125.703, 9.91, 1.43387),
        (-345.742, 0.2, None),
        (91.604, 9.81, 1.497),  # 15
        (-4870.803, 0.2, None),
        (59.426, 6.65, 1.5924),
        (110.806, d18, None),
        (193.1, 1.0, 1.883),
        (15.942, 5.75, None),  # 20
        (-84.825, 5.62, 1.80518),
        (-15.435, 1.0, 1.755),
        (28.946, 1.04, None),
        (23.521, 5.14, 1.60342),
        (-34.224, 1.35, None),  # 25
        (-21.891, 1.0, 1.83481),
        (-73.757, d27, None),
        (-27.948, 1.0, 1.7432),
        (45.763, 3.34, 1.84666),
        (-1456.063, d30, None),  # 30
        (0.0, 1.3, None),
        (327.417, 4.88, 1.65844),
        (-37.552, 0.15, None),
        (83.507, 3.2, 1.51823),
        (-244.441, 0.15, None),  # 35
        (51.232, 7.0, 1.51633),
        (-36.909, 1.8, 1.834),
        (246.588, 35.2, None),
        (65.751, 5.88, 1.48749),
        (-46.5, 1.67, None),  # 40
        (-96.271, 1.8, 1.83481),
        (24.286, 8.0, 1.51742),
        (-47.829, 0.5, None),
        (240.698, 6.93, 1.48749),
        (-36.398, 1.8, 1.834),  # 45
        (-175.777, 0.18, None),
        (27.258, 4.9, 1.51633),
        (121.4, 4.5, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.51633),  # 50
        (0.0, 7.86, None),  # 51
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
print(json.dumps(out))
