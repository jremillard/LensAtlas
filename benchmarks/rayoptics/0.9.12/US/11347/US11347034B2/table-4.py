"""Zoom lens, 23 elements, 9.3 to 446.4 mm, f/2 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d16, d18, d21, d25
    1: (1.5, 3.4, 110.61, 10.04, 3.5),
    2: (69.96, 3.86, 20.36, 30.22, 4.66),
    3: (117.33, 5.17, 3.46, 1.75, 1.34),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    11: (0.0, -8.6561e-07, 2.2423e-05, -3.83396e-07, 7.7397e-08, -8.83966e-10, -1.85376e-10, 8.59974e-13, 9.40868e-15, -5.25839e-15, 4.6812e-16),
    12: (0.0, 7.57609e-06, 1.97724e-05, 7.61624e-07, -2.79161e-07, 8.34294e-08, -9.4426e-09, 5.44052e-10, -1.14469e-11, -1.89925e-13, 6.32462e-15),
}  # fmt: skip


def rows(d10, d16, d18, d21, d25):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (572.78489, 3.0, 1.806098),  # 1
        (156.19081, 1.073, None),
        (157.47493, 16.68882, 1.43387),
        (-352.73583, 11.15, None),
        (153.93799, 8.87251, 1.43387),  # 5
        (495.01541, 0.2, None),
        (122.47704, 9.65614, 1.43387),
        (390.73473, 0.2, None),
        (151.18223, 6.79565, 1.43387),
        (413.82995, d10, None),  # 10
        (-202.81897, 1.0, 2.0509),
        (38.19919, 8.44837, None),
        (-38.93581, 0.9, 1.816),
        (62.28215, 0.7, None),
        (49.53909, 7.03623, 1.89286),  # 15
        (-47.47829, d16, None),
        (-49.3632, 1.1, 1.816),
        (359.91311, d18, None),
        (-60.459, 1.3, 1.717004),
        (78.49067, 3.83059, 1.84649),  # 20
        (1073.38482, d21, None),
        (486.65054, 5.87641, 1.607379),
        (-52.74248, 0.15, None),
        (-944.01984, 3.51644, 1.518229),
        (-134.01898, d25, None),  # 25
        (0.0, 1.0, None),
        (39.06865, 9.43204, 1.48749),
        (-98.06367, 1.5, 1.834),
        (-2415.03003, 0.15, None),
        (36.73108, 8.3091, 1.48749),  # 30
        (-86.27365, 1.5, 1.882997),
        (30.30129, 50.0, None),
        (-120.62916, 4.64093, 1.517417),
        (-35.36457, 2.0, None),
        (63.07563, 1.2, 1.785896),  # 35
        (31.79036, 6.49533, 1.517417),
        (-109.65039, 1.5, None),
        (76.16107, 5.44373, 1.517417),
        (-36.25647, 1.2, 1.834807),
        (48.07162, 0.66799, None),  # 40
        (33.72522, 5.0, 1.48749),
        (-113.62839, 3.8, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.5168),
        (0.0, 12.05, None),  # 45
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
