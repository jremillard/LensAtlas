"""Zoom lens, 10 elements, 39.33 to 101.33 mm, f/3.9 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (4.933, 14.358, 7.249501),
    2: (11.853, 7.437, 24.382577),
    3: (16.913, 2.377, 51.015753),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 5.3413e-05, 1.4744e-07, 4.3055e-09),
}  # fmt: skip


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (24.137, 1.2, 1.80518),  # 1
        (18.493, 0.3, None),
        (16.628, 3.13, 1.48749),
        (76.831, d4, None),
        (0.0, 2.1, None),  # 5
        (-12.54, 1.2, 1.7725),
        (60.207, 3.42, 1.76182),
        (-14.176, 0.15, None),
        (82.068, 2.2, 1.51823),
        (-17.833, 0.8, None),  # 10
        (-11.951, 1.2, 1.80518),
        (91.76, 3.75, 1.6968),
        (-12.508, d13, None),
        (-31.577, 2.74, 1.84666),
        (-19.29, 0.98, None),  # 15
        (-21.191, 1.54, 1.7725),
        (-211.645, 3.15, None),
        (-24.322, 1.85, 1.6968),
        (-112.441, d19, None),  # 19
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
