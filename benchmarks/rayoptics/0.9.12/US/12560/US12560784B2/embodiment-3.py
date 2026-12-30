"""Projection zoom lens, 60 degrees half field, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.37  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d9, d12, d15, d19, d35
    1: (10900.0, 14.722, 25.883, 1.676, 3.695, 8.039, 5.068, 15.065),
    2: (10900.0, 14.0, 25.166, 2.476, 3.481, 10.604, 3.356, 15.065),
    3: (1450.0, 15.209, 26.054, 1.018, 3.695, 8.039, 5.068, 15.065),
    4: (1450.0, 14.452, 25.335, 1.855, 3.481, 10.604, 3.356, 15.065),
    5: (1000.0, 15.473, 26.138, 0.67, 3.695, 8.039, 5.068, 15.065),
    6: (1000.0, 14.738, 25.427, 1.477, 3.481, 10.604, 3.356, 15.065),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-10.28, 0.000256214, -1.65047e-06, 8.61548e-08, -3.95031e-09, 6.48932e-11, -1.34188e-12, 3.90508e-14, -1.69162e-16, -1.69107e-17, 3.86354e-19, -3.42934e-21, 1.16276e-23, 0.0, 0.0),
    2: (-100.0, 0.000172672, 8.07117e-06, -4.31471e-08, -2.54588e-09, -7.82864e-11, 4.27445e-12, -1.56545e-13, 4.10349e-15, -5.0751e-17, 2.14054e-19, 2.32114e-23, 1.82729e-24, 0.0, 0.0),
    20: (0.0, 0.0, -6.39966e-05, 0.0, 1.96912e-07, 0.0, -8.43534e-12, 0.0, -2.66355e-12, 0.0, 6.77398e-15, 0.0, 5.00647e-27, 0.0, 1.95468e-30),
    21: (-11.142, 0.0, -2.44004e-05, 0.0, 1.74843e-07, 0.0, -4.82077e-10, 0.0, 1.36551e-12, 0.0, -6.4395e-15, 0.0, 3.55555e-27, 0.0, 1.91126e-30),
}  # fmt: skip


def rows(d4, d6, d9, d12, d15, d19, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (-31.925, 5.0, 1.53116),  # 1
        (-69.616, 20.969, None),
        (53.658, 3.0, 1.90043),
        (26.168, d4, None),
        (333.95, 2.0, 1.90043),  # 5
        (21.961, d6, None),
        (-91.514, 2.0, 1.72916),
        (25.283, 9.0, 1.76182),
        (-49.528, d9, None),
        (49.923, 8.0, 1.76182),  # 10
        (-24.583, 1.837, 1.98612),
        (50.502, d12, None),
        (78.023, 1.2, 1.734),
        (33.567, 9.0, 1.69895),
        (-32.065, d15, None),  # 15
        (0.0, 2.0, None),
        (-145.677, 3.736, 1.86966),
        (-22.645, 1.2, 1.90043),
        (124.744, d19, None),
        (0.0, 2.0, 1.58913),  # 20
        (36.202, 0.1, None),
        (26.378, 10.904, 1.74077),
        (-17.927, 2.0, 1.90043),
        (28.086, 9.258, 1.48749),
        (-25.601, 0.1, None),  # 25
        (-63.03, 1.2, 2.00069),
        (40.834, 8.6, 1.48749),
        (-33.235, 0.1, None),
        (71.777, 1.2, 2.001),
        (35.238, 8.789, 1.497),  # 30
        (-71.773, 0.1, None),
        (69.781, 11.0, 1.497),
        (-35.788, 2.0, None),
        (0.0, 39.6, 1.5168),
        (0.0, d35, None),  # 35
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
