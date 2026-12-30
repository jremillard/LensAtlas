"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 38
EPD = 0.39  # no value depends on it

POSITIONS = {  # d35, d37, d46, d51
    1: (62.46, 20.16, 24.81, 1.8618),
    2: (57.19, 21.81, 28.43, 1.8618),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-0.86909109, -0.00023589987, 0.00011794733, -4.9195506e-06, -1.5115651e-08, 6.1514068e-09, -1.1239681e-10, -2.7786619e-12, 1.1193369e-13, -8.7456021e-18, -4.6755755e-17, 4.4960396e-19, 9.2128514e-21, -1.6684446e-22, -5.5849418e-25, 2.5777096e-26, -7.0987726e-29, -1.5127685e-30, 9.0313647e-33),
    2: (0.0181055, -8.0796828e-06, 5.5721266e-05, 4.3109574e-07, -1.7831145e-07, 2.3886036e-09, 2.2242245e-10, -4.9747901e-12, -1.6742102e-13, 5.3018699e-15, 6.099969e-17, -3.0309322e-18, -5.4373798e-21, 9.8659369e-22, -3.7013062e-24, -1.6823534e-25, 1.1974984e-27, 1.1883262e-29, -1.1140664e-31),
}  # fmt: skip


def rows(d35, d37, d46, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-28.727, 4.5001, 1.53158),  # 1
        (-61.3137, 5.2965, None),
        (72.5464, 2.3, 1.804),
        (38.9813, 18.812, None),
        (346.1093, 2.0, 1.62299),  # 5
        (28.3268, 9.7795, None),
        (59.6037, 7.9165, 1.64769),
        (-1089.8807, 0.2623, None),
        (0.0, 45.0, 1.5168),
        (0.0, 1.2784, None),  # 10
        (-111.3032, 5.9528, 1.804),
        (-31.23, 1.4339, None),
        (-26.0136, 1.2993, 1.80518),
        (-1576.6766, 3.2501, None),
        (-62.1675, 6.9132, 1.804),  # 15
        (-34.4928, 0.1998, None),
        (124.2991, 16.054, 1.497),
        (-48.8832, 0.1999, None),
        (123.3876, 19.1242, 1.43875),
        (-45.8118, 1.7995, 1.84666),  # 20
        (-247.3354, 21.6093, None),
        (-110.794, 6.277, 1.83481),
        (-105.36, 21.6093, None),
        (106.3426, 18.3782, 1.84666),
        (-415.6548, 0.2007, None),  # 25
        (46.8211, 16.2501, 1.80518),
        (79.3591, 18.0734, None),
        (-256.0957, 2.0007, 1.80518),
        (73.1968, 10.15, None),
        (-128.999, 2.0002, 1.80518),  # 30
        (86.8944, 42.5648, None),
        (-655.3142, 17.4163, 1.804),
        (-71.7411, 80.0, None),
        (74.0596, 2.0002, 1.80518),
        (58.0933, d35, None),  # 35
        (72.3811, 7.1191, 1.80518),
        (1400.0588, d37, None),
        (0.0, 25.6642, None),
        (-74.6995, 1.2001, 1.84666),
        (65.634, 0.2002, None),  # 40
        (55.6856, 10.1996, 1.497),
        (-45.8592, 0.3919, None),
        (88.991, 10.8451, 1.497),
        (-36.348, 0.1043, None),
        (-35.9733, 1.2007, 1.8061),  # 45
        (-247.6582, d46, None),
        (86.9919, 6.6118, 1.85896),
        (-264.4813, 2.0102, 1.48749),
        (-368.5542, 18.5, None),
        (0.0, 42.8, 1.5168),  # 50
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
