"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d10, d29
    1: (0.6372, 15.8933, 0.0001471677),
    2: (0.6113, 15.8865, 2.58205e-05),
    3: (0.5855, 15.8796, 9.08801e-05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.0059921, 0.0011963, 2.9393e-05, -9.7056e-05, 1.7693e-05, -9.6955e-07, -5.3643e-08, 8.9497e-09, -3.8363e-10, 6.1374e-12),
    2: (-3.7978, 0.0055227, 0.0012885, -0.00037677, 3.7826e-05, 1.1406e-07, -9.6844e-07, 1.0403e-07, 5.7356e-09, -1.3013e-09, 4.8531e-11),
    20: (0.0, 0.0, 0.012745, -0.0068868, 0.0032482, 0.00057189, -0.0013761, 0.00049591, -4.6582e-05, 0.0, 0.0),
    21: (0.0, 0.0, 0.013359, -0.009146, 0.0077602, -0.0036157, 0.00061874, 4.0942e-05, -1.5675e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-13.2467, 1.1882, 1.491),  # 1
        (141.6726, d2, None),
        (13.3658, 0.5941, 1.6968),
        (6.395, 2.7811, None),
        (90.827, 0.465, 1.6968),  # 5
        (5.9406, 2.1491, None),
        (-22.4712, 0.3737, 1.60311),
        (5.973, 3.377, 1.68893),
        (-5.973, 0.3272, 1.80518),
        (54.8422, d10, None),  # 10
        (22.0405, 0.7026, 1.80518),
        (-49.0666, 2.7553, None),
        (0.0, 2.4712, None),
        (-5.6913, 0.2067, 1.7725),
        (-24.3374, 0.0344, None),  # 15
        (4.44, 1.4999, 1.64769),
        (-3.2502, 0.2067, 1.804),
        (3.7214, 1.6566, 1.497),
        (-3.7214, 0.0517, None),
        (-5.7402, 0.5338, 1.51007),  # 20
        (-12.9074, 0.0517, None),
        (10.6987, 1.5636, 1.497),
        (-2.87, 0.2239, 1.79952),
        (4.757, 1.5206, 1.48749),
        (-7.3306, 0.0517, None),  # 25
        (10.7312, 1.679, 1.497),
        (-4.9797, 3.8025, None),
        (0.0, 6.9399, 1.5168),
        (0.0, d29, None),  # 29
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
