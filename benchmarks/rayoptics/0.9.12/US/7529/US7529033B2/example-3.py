"""Projection lens, 16 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d2, d10, d30
    1: (0.5738, 22.3562, 0.0002352707),
    2: (0.5552, 22.3473, 0.0004332157),
    3: (0.5357, 22.3384, 0.0002489219),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    1: (-0.2, 0.0029334, 0.0012155, 0.00011038, -0.00010895, 1.8307e-05, -9.8591e-07, -5.5122e-08, 9.4861e-09, -4.1053e-10, 5.4154e-12),
    2: (-3.7978, 0.0026695, 0.0015322, -0.0003971, 4.3215e-05, 2.7172e-07, -1.0444e-06, 1.0618e-07, 5.9712e-09, -1.3742e-09, 5.4108e-11),
    20: (0.0, 0.0, 0.0030774, -0.0057463, 0.003546, 0.00049393, -0.0013662, 0.00051962, -6.1998e-05, 0.0, 0.0),
    21: (0.0, 0.0, 0.0043644, -0.007972, 0.0076558, -0.0034579, 0.00064321, 8.845e-06, -1.37e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (-15.315, 1.4656, 1.491),  # 1
        (113.4166, d2, None),
        (19.797, 0.7106, 1.6968),
        (7.4568, 2.9385, None),
        (44.4137, 0.533, 1.62041),  # 5
        (5.7756, 3.3509, None),
        (-11.8875, 0.4486, 1.497),
        (6.1685, 4.6013, 1.69895),
        (-6.1685, 0.3997, 1.84666),
        (-717.8035, d10, None),  # 10
        (10.1505, 0.6363, 1.62004),
        (67.1454, 3.5531, None),
        (0.0, 3.1238, None),
        (-6.1346, 0.2888, 1.804),
        (-27.2063, 0.0444, None),  # 15
        (4.8306, 1.7763, 1.6398),
        (-4.3956, 0.2221, 1.804),
        (3.5776, 1.9192, 1.497),
        (-4.1451, 0.0444, None),
        (-8.0752, 0.5996, 1.51007),  # 20
        (-11.6868, 0.0444, None),
        (11.9634, 1.6512, 1.48749),
        (-3.4939, 0.2221, 1.7859),
        (4.9855, 1.4855, 1.51633),
        (-13.8531, 0.0666, None),  # 25
        (11.2459, 1.6534, 1.497),
        (-5.4975, 1.4079, None),
        (0.0, 4.941, 1.58913),
        (0.0, 4.9632, 1.5168),
        (0.0, d30, None),  # 30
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
