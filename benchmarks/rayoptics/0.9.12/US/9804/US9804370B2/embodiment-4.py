"""Zoom lens, 27 elements, 10 to 800 mm, f/1.8 to 4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 32
EPD = 0.5  # no value depends on it

POSITIONS = {  # d14, d21, d28, d31, d51
    1: (2.65, 276.48, 13.66, 4.83, 14.949292),
    2: (136.75, 107.28, 9.62, 43.97, 14.966353),
    3: (177.42, 4.73, 8.25, 107.23, 15.143846),
}

ASPHERES = {  # surface: K, A4, A6, A8
    15: (-567.078, 1.4582e-06, -8.19984e-10, 4.57496e-13),
    22: (-27.2744, -1.02316e-07, -2.24758e-12, -1.15884e-16),
}  # fmt: skip


def rows(d14, d21, d28, d31, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (540.51891, 6.0, 1.85478),  # 1
        (333.53068, 2.4461, None),
        (354.5479, 17.42717, 1.43387),
        (-93758.76385, 0.2, None),
        (1909.26865, 6.0, 1.639999),  # 5
        (329.60361, 4.69068, None),
        (407.5606, 14.50916, 1.43387),
        (-12544.99821, 45.79065, None),
        (326.40246, 19.33977, 1.43387),
        (-3395.16984, 0.25, None),  # 10
        (234.85405, 20.84581, 1.43387),
        (2210.13952, 1.2, None),
        (202.41101, 12.37011, 1.496999),
        (383.48455, d14, None),
        (457.43359, 2.35, 1.882997),  # 15
        (41.03229, 14.54481, None),
        (-55.72869, 1.45, 1.772499),
        (69.92511, 9.21164, 1.808095),
        (-63.35971, 1.69693, None),
        (-48.05236, 2.0, 1.696797),  # 20
        (-286.06046, d21, None),
        (374.72769, 8.00938, 1.603112),
        (-183.57781, 0.98756, None),
        (168.50932, 12.54292, 1.43875),
        (-162.33229, 0.51071, None),  # 25
        (225.78128, 2.5, 1.749505),
        (90.58423, 8.02203, 1.43875),
        (316.71179, d28, None),
        (125.63978, 2.5, 1.84666),
        (79.75788, 14.23865, 1.59349),  # 30
        (-369.39822, d31, None),
        (0.0, 4.90749, None),
        (-72.13544, 1.8, 1.816),
        (60.43089, 5.13557, 1.808095),
        (-237.28216, 7.55722, None),  # 35
        (-28.78125, 1.49977, 1.816),
        (72.49578, 10.08032, 1.548141),
        (-28.55262, 16.01812, None),
        (194.31854, 9.07524, 1.531717),
        (-44.35136, 1.49161, None),  # 40
        (-104.49421, 1.5, 1.882997),
        (50.24421, 8.69548, 1.518229),
        (-42.76309, 0.49453, None),
        (151.55145, 6.51018, 1.496999),
        (-36.61436, 1.5, 1.882997),  # 45
        (-449.26887, 1.00055, None),
        (79.39231, 5.7326, 1.522494),
        (-95.65061, 10.0, None),
        (0.0, 33.0, 1.60859),
        (0.0, 13.2, 1.51633),  # 50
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
