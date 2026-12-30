"""Zoom lens, 9 elements, 9.99 to 30 mm, f/3.78 to 7.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d15, d19
    1: (32.5814, 15.5729, 0.500808),
    2: (8.8953, 26.864, 0.5015),
    3: (1.0, 38.1671, 0.502235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6705, -1.4385e-05, -3.3968e-07, 1.4085e-09, -2.4626e-12),
    2: (-0.9925, 0.00010188, -2.2274e-07, -3.1358e-09, 2.402e-11),
    11: (-0.6982, -3.1e-05, 9.3926e-07, -2.191e-08, 7.0187e-10),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (23.28, 1.3, 1.85135),  # 1
        (8.7, 9.0142, None),
        (-114.647, 1.6647, 1.6935),
        (46.2589, 0.1, None),
        (23.4802, 3.4348, 1.902),  # 5
        (86.7048, d6, None),
        (11.1533, 2.7, 1.816),
        (6.4045, 2.7, 1.60729),
        (22.207, 3.0, None),
        (0.0, 0.7015, None),  # 10
        (10.9429, 2.6859, 1.5588),
        (13.6285, 1.0895, None),
        (85.4236, 2.7, 1.801),
        (10.0059, 2.4961, 1.603),
        (-19.9649, d15, None),  # 15
        (23.2917, 2.0, 1.48749),
        (21.6426, 3.0, None),
        (0.0, 3.0, 1.5168),
        (0.0, d19, None),  # 19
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
