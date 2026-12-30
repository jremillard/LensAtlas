"""Zoom projection lens, 11 elements, 20.55 to 32.05 mm, f/1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d8, d10, d14, d16, d18, d20, d24
    1: (1e10, 0.95738, 11.45649, 15.98133, 11.55478, 2.7149, 0.5, 0.7, 9.0925),
    2: (1e10, 0.95738, 4.34484, 10.36014, 16.97503, 2.33827, 0.89124, 7.99798, 9.0925),
    3: (1e10, 0.95738, 1.15096, 0.81918, 21.67997, 0.7, 2.17917, 16.37823, 9.0925),
    4: (7200.0, 1.00144, 11.45649, 15.98133, 11.55478, 2.7149, 0.5, 0.7, 9.0925),
    5: (1700.0, 1.14156, 11.45649, 15.98133, 11.55478, 2.7149, 0.5, 0.7, 9.0925),
    6: (1000.0, 1.26685, 11.45649, 15.98133, 11.55478, 2.7149, 0.5, 0.7, 9.0925),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.28124e-05, -7.7202e-08, 2.85372e-10, -4.53387e-13, 3.05335e-16),
    4: (0.468172, 9.02544e-06, -9.78557e-08, 2.10056e-10, -3.42224e-14, -8.15677e-16),
    19: (0.0, -2.167e-05, -4.51762e-08, 6.62042e-12, -1.35685e-13, 1.35733e-15),
    20: (8.57459, -6.94481e-06, -3.15546e-08, 7.68963e-11, -2.39733e-13, 1.43474e-15),
}  # fmt: skip


def rows(d6, d8, d10, d14, d16, d18, d20, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (37.50919, 2.3, 1.746398),  # 1
        (20.37389, 7.11, None),
        (77.78855, 2.5, 1.531987),
        (25.91731, 12.81, None),
        (-23.44651, 1.65, 1.488976),  # 5
        (-125.97711, d6, None),
        (-137.07615, 4.78, 1.753999),
        (-37.54786, d8, None),
        (42.84232, 3.94, 1.753999),
        (253.00296, d10, None),  # 10
        (61.97277, 3.94, 1.775817),
        (-61.97277, 1.3, 1.854159),
        (-769.9832, 9.03, None),
        (0.0, d14, None),
        (-20.24381, 1.15, 1.746398),  # 15
        (90.95572, d16, None),
        (59.99538, 8.73, 1.488976),
        (-22.65899, d18, None),
        (-192.36222, 3.11, 1.531987),
        (-61.14919, d20, None),  # 20
        (47.53963, 6.61, 1.488976),
        (-73.61163, 1.73, None),
        (0.0, 29.2, 1.518052),
        (0.0, d24, None),  # 24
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
out["bf_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["bf_6"] = focus(lens)
print(json.dumps(out))
