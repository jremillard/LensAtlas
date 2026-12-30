"""Zoom lens, 6 elements, 3.762 to 10.268 mm, f/2.88 to 5.17. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

POSITIONS = {  # d2, d7, d13
    1: (4.961, 0.452, 0.102),
    2: (1.985, 0.762, 2.74),
    3: (0.646, 1.362, 3.46),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.00421776, -0.000166415, -5.21394e-06, 3.5002e-07),
    2: (0.0, 0.00509199, -6.11707e-05, 0.000164833, -3.51411e-05),
    3: (0.0, -0.0023692, 8.39052e-05, -2.64407e-05, -1.59758e-05),
    4: (0.0, 0.0044302, 0.000143378, -0.000277549, 2.71469e-05),
    6: (0.0, -0.00643075, -0.0150037, 0.00824496, -0.00407997),
    7: (0.0, -0.0122504, -0.00446868, 0.00152961, -0.000658218),
    8: (0.0, -0.0252125, 0.00645131, 0.000513176, -0.000314722),
    10: (0.0, 0.0157, -0.00550692, 0.000554627, -6.39857e-05),
    12: (0.0, -0.00488553, 0.000203789, 1.10458e-05, -7.98793e-07),
    13: (0.0, -0.00266149, -8.67757e-05, 1.38722e-05, -4.87221e-07),
}  # fmt: skip


def rows(d2, d7, d13):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (27.2351, 0.7, 1.74329),  # 1
        (2.7879, d2, None),
        (2.9657, 1.9092, 1.58912),
        (-9.5923, 0.8658, None),
        (0.0, 0.3703, None),  # 5
        (26.9866, 1.3709, 1.59201),
        (-2.97, d7, None),
        (-2.813, 0.6, 1.99683),
        (-136.6789, 0.5773, None),
        (-9.3166, 0.7496, 1.74926),  # 10
        (-12.335, 1.1741, None),
        (12.4606, 1.8106, 1.98996),
        (-1445.888, d13, None),
        (0.0, 0.3, 1.5168),
        (0.0, 0.3, None),  # 15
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[12:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
