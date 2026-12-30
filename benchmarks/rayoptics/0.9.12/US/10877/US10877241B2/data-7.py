"""Zoom lens, 19 elements, 72.1 to 289 mm, f/4.6 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 435.8  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d25, d28, d33
    1: (2.89, 18.49, 4.79, 8.65, 17.79, 11.22, 12.911916),
    2: (35.97, 9.43, 7.18, 4.58, 12.22, 11.73, 28.707886),
    3: (67.62, 1.61, 10.58, 1.04, 0.99, 17.44, 42.221613),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    32: (1.52417, -1.16506e-05, 2.03132e-08, 1.48328e-10, -1.42916e-13),
    33: (0.0, -2.24227e-05, 1.64688e-08, 6.39811e-11, -1.7958e-13),
}  # fmt: skip


def rows(d5, d10, d13, d16, d25, d28, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (83.619, 5.07, 1.59349),  # 1
        (477.088, 0.2, None),
        (94.318, 2.0, 1.65412),
        (44.281, 7.13, 1.497),
        (222.372, d5, None),  # 5
        (1259.011, 1.1, 1.72916),
        (78.807, 1.32, None),
        (-113.995, 1.1, 1.7725),
        (33.312, 2.4, 1.85478),
        (99.141, d10, None),  # 10
        (0.0, 0.5, None),
        (37.066, 3.64, 1.53775),
        (-116.53, d13, None),
        (-27.627, 1.2, 1.72825),
        (33.492, 3.51, 1.92119),  # 15
        (-78.748, d16, None),
        (-2860.926, 2.89, 1.51633),
        (-29.644, 0.15, None),
        (81.848, 4.26, 1.51742),
        (-24.495, 1.2, 2.0509),  # 20
        (63.979, 0.87, None),
        (520.261, 2.46, 1.69895),
        (-47.925, 0.15, None),
        (41.136, 3.37, 1.72047),
        (-147.384, d25, None),  # 25
        (1790.92, 2.12, 1.8081),
        (-60.946, 1.0, 1.804),
        (30.204, d28, None),
        (-102.729, 1.2, 1.497),
        (53.334, 5.63, 1.6134),  # 30
        (-65.106, 3.37, None),
        (-29.146, 1.8, 1.497),
        (-118.468, d33, None),  # 33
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
