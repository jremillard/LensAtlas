"""Projection lens with variable focal length, 7 elements, 1 to 1.1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.923, 0.105, 0.668, -0.0101345),
    2: (0.799, 0.16, 0.69, -0.01151563),
    3: (0.723, 0.197, 0.705, -0.01212103),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16
    1: (-90.88598, -0.178577, 1.29324, -1.43352, 0.680819, -0.400403, 1.07004, -0.673289, 1.41183, -4.73125, 3.22017, 13.8705, -41.5035, 45.3539, -17.671),
    2: (-90.99957, -0.124648, 1.23654, 0.792092, -6.07632, 5.82185, 3.14279, -2.45136, -4.5706, 10.0262, -30.4151, 27.516, -41.3654, 121.484, -90.8613),
    8: (0.0, 0.0, -0.218627, 0.0, -1.22597, 0.0, 3.89111, 0.0, -21.6416, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, -0.106853, 0.0, -0.726384, 0.0, 0.472293, 0.0, -6.76597, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (8.299, 0.209, 1.491),  # 1
        (3.14, 0.358, None),
        (-3.495, 0.063, 1.4875),
        (0.943, d4, None),
        (2.144, 0.179, 1.804),  # 5
        (-4.596, 0.157, None),
        (0.0, 1.019, None),
        (9.512, 0.313, 1.5686),
        (-1.124, d9, None),
        (-1.119, 0.06, 1.8052),  # 10
        (2.037, 0.145, None),
        (-5.837, 0.391, 1.713),
        (-1.509, 0.005, None),
        (2.67, 0.356, 1.713),
        (-2.162, d15, None),  # 15
        (0.0, 1.268, 1.5163),
        (0.0, d17, None),  # 17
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
print(json.dumps(out))
