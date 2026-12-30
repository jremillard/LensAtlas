"""Zoom lens, 15 elements, 1 to 33.723 mm, f/2.88 to 4.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d19, d25, d28, d31
    1: (0.169, 10.213, 0.338, 2.059, 2.302, 0.16009),
    2: (2.672, 5.87, 2.0, 1.985, 2.376, 0.159583),
    3: (7.167, 2.777, 3.588, 1.068, 3.206, 0.159463),
    4: (8.93, 1.272, 4.129, 0.793, 3.481, 0.158226),
    5: (10.062, 0.237, 4.13, 2.843, 1.431, 0.155477),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 0.00581241, -0.00180639, 0.00023425, -1.18301e-05),
    9: (0.0, 0.00739965, -4.11593e-05, -1.16228e-05, -7.84965e-05),
    13: (0.0, -0.00175118, -0.000217517, 7.22426e-05, 0.0),
    15: (0.589204, -0.00995337, -0.00185934, -9.91149e-05, -0.000270293),
    23: (0.0, 0.00508026, 8.62361e-05, -0.000379216, 0.000253729),
}  # fmt: skip


def rows(d7, d13, d19, d25, d28, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (24.0711, 0.316, 1.91082),  # 1
        (9.6397, 1.179, 1.497),
        (-170.2927, 0.023, None),
        (10.0481, 0.654, 1.603),
        (32.5872, 0.023, None),  # 5
        (14.0309, 0.528, 1.603),
        (54.3531, d7, None),
        (0.0, 0.226, 1.88072),
        (2.2079, 1.076, None),
        (-6.6061, 0.135, 1.84548),  # 10
        (5.6597, 0.023, None),
        (4.5669, 0.564, 1.94595),
        (-69.9367, d13, None),
        (0.0, 0.248, None),
        (2.318, 0.808, 1.76802),  # 15
        (41.2872, 0.135, 1.79978),
        (2.2033, 0.124, None),
        (6.3185, 0.226, 1.77263),
        (-7.5875, d19, None),
        (-3.3829, 0.135, 1.75119),  # 20
        (45.2652, 0.048, None),
        (4.2865, 0.394, 1.8039),
        (-4.5371, 0.147, None),
        (15.1649, 0.113, 1.8055),
        (2.8191, d25, None),  # 25
        (3.5641, 0.632, 1.59535),
        (-2.5023, 0.124, 1.80258),
        (-6.3517, d28, None),
        (0.0, 0.097, 1.5168),
        (0.0, 0.226, 1.5544),  # 30
        (0.0, d31, None),  # 31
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
