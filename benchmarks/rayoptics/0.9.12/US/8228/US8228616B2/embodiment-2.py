"""Zoom lens, 17 elements, 4.23 to 6.1 mm, f/1.66 to 1.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.21  # no value depends on it

POSITIONS = {  # d8, d16, d27, d32
    1: (0.84, 48.81, 12.54, 5.97),
    2: (35.65, 14.0, 8.8, 9.71),
    3: (47.26, 2.39, 12.53, 5.98),
    4: (17.09, 32.57, 11.04, 7.47),
    5: (42.62, 7.04, 9.09, 9.42),
    6: (11.05, 38.6, 11.66, 6.85),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    12: (-11.0481, 0.0, 5.68929e-05, 0.0, -9.31431e-08, 0.0, 1.95577e-09, 0.0, -4.65699e-12, 0.0, 5.82349e-14),
    23: (4.57308, 2.12129e-05, 0.0, -2.14454e-06, 0.0, -3.2541e-09, 0.0, 1.6998e-10, 0.0, -9.8047e-13, 0.0),
    24: (-4.8606, 4.33522e-06, 0.0, -3.73578e-06, 0.0, 2.2222e-08, 0.0, -7.12145e-11, 0.0, 0.0, 0.0),
    28: (0.00924307, 0.0, 1.95898e-05, 0.0, -2.24315e-07, 0.0, 1.90519e-09, 0.0, 2.03321e-11, 0.0, 0.0),
    29: (-7.3054, 0.0, 3.01647e-05, 0.0, -2.05498e-07, 0.0, 2.01927e-09, 0.0, 2.15171e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d27, d32):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (301.174, 3.2, 1.84666),  # 1
        (80.298, 1.68, None),
        (103.728, 7.87, 1.59319),
        (-426.609, 0.2, None),
        (59.636, 8.61, 1.497),  # 5
        (453.779, 0.2, None),
        (53.838, 4.55, 1.83481),
        (109.172, d8, None),
        (63.931, 1.15, 2.00069),
        (10.905, 3.88, None),  # 10
        (110.681, 1.0, 1.864),
        (30.264, 2.64, None),
        (-26.486, 0.85, 1.7725),
        (39.205, 0.85, None),
        (30.538, 3.1, 1.94595),  # 15
        (-55.676, d16, None),
        (0.0, 2.73, None),
        (90.027, 0.8, 1.883),
        (15.533, 4.2, 1.84666),
        (-25.123, 0.13, None),  # 20
        (-22.301, 0.8, 2.0033),
        (65.433, 4.75, None),
        (46.951, 3.6, 1.58313),
        (-26.833, 0.2, None),
        (-211.791, 2.0, 1.48749),  # 25
        (-34.814, 0.8, 1.80518),
        (-237.687, d27, None),
        (30.529, 3.6, 1.58313),
        (-48.824, 0.2, None),
        (90.537, 0.9, 1.92286),  # 30
        (28.913, 3.5, 1.51633),
        (-37.602, d32, None),
        (0.0, 0.8, 1.5242),
        (0.0, 2.43, 1.544),
        (0.0, 1.5, None),  # 35
        (0.0, 20.0, 1.58913),
        (0.0, 0.5, 1.49831),
        (0.0, 0.5, None),  # 38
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
print(json.dumps(out))
