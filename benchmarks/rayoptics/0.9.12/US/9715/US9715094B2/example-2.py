"""Zoom lens, 13 elements, 18.6 to 44.95 mm, f/3.59 to 5.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.93  # no value depends on it

POSITIONS = {  # d9, d11, d13, d22, d24
    1: (20.69, 1.82, 3.36, 3.4, 35.537808),
    2: (12.99, 2.36, 2.82, 2.75, 41.912268),
    3: (1.59, 3.65, 1.54, 1.3, 66.630111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -4.18951e-05, 1.10198e-08, -3.16464e-09, 8.52289e-11, -7.29854e-13),
}  # fmt: skip


def rows(d9, d11, d13, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (60.472, 4.77, 1.60311),  # 1
        (285.137, 0.9, None),
        (32.155, 1.45, 1.83481),
        (16.775, 8.0, None),
        (-81.988, 1.2, 1.7725),  # 5
        (20.229, 4.57, None),
        (25.856, 4.72, 1.80518),
        (1057.92, 1.1, 1.804),
        (60.963, d9, None),
        (84.795, 2.04, 1.60311),  # 10
        (-29.075, d11, None),
        (-28.863, 0.7, 1.834),
        (140.037, d13, None),
        (26.627, 2.86, 1.63854),
        (-88.843, 1.26, None),  # 15
        (0.0, 2.0, None),
        (22.681, 3.77, 1.60311),
        (-42.787, 0.75, 1.85026),
        (-442.053, 2.83, None),
        (-34.449, 0.7, 1.7495),  # 20
        (22.95, 1.71, 1.84666),
        (32.982, d22, None),
        (125.415, 3.41, 1.58313),
        (-21.604, d24, None),  # 24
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
