"""Zoom lens for a 35 mm camera, 8 elements, 36.22 to 68.3 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (30.0, 38.86),
    2: (13.2, 46.81),
    3: (0.8, 57.86),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9, A10, A11, A12
    13: (-7.54546, 1.77893e-07, -2.09121e-07, 5.36071e-08, 2.19981e-08, 4.45507e-09, 6.63674e-10, 7.76937e-11, 6.54205e-12, 1.21333e-13),
    14: (-14.333, 4.53363e-06, 1.8303e-06, 2.67232e-07, 2.97545e-08, 2.85368e-09, 2.82284e-10, 3.89524e-11, 7.66816e-12, 1.64786e-12),
}  # fmt: skip


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (105.572, 1.4, 1.72),  # 1
        (25.981, 2.4, None),
        (45.021, 1.4, 1.7725),
        (30.015, 5.0, None),
        (28.568, 3.2, 1.7847),  # 5
        (48.386, d6, None),
        (19.592, 4.0, 1.60311),
        (213.689, 2.6, None),
        (19.245, 3.6, 1.60311),
        (53.724, 0.7, None),  # 10
        (492.523, 4.5, 1.80518),
        (16.307, 2.8, None),
        (-26.218, 1.5, 1.7725),
        (-29.215, 0.2, None),
        (26.166, 2.0, 1.6727),  # 15
        (90.185, d16, None),  # 16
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
