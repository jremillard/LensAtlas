"""Zoom lens, 11 elements, 29 to 87 mm, f/3.6 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d20
    1: (35.76, 3.3, 7.48, 36.7192),
    2: (12.08, 6.38, 5.27, 52.47595),
    3: (1.35, 10.03, 1.36, 73.06504),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -6.9482e-06, -3.0673e-09, -3.5008e-11),
}  # fmt: skip


def rows(d8, d13, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (65.072, 1.2, 1.60311),  # 1
        (19.951, 8.83, None),
        (116.727, 1.5, 1.6779),
        (35.217, 0.7, None),
        (38.618, 3.5, 1.84666),  # 5
        (91.125, 0.2, None),
        (63.982, 3.0, 1.58547),
        (47.372, d8, None),
        (25.175, 4.45, 1.58913),
        (-57.616, 0.1, None),  # 10
        (31.872, 4.64, 1.51742),
        (-28.042, 1.0, 1.80518),
        (236.003, d13, None),
        (-108.075, 7.29, 1.80518),
        (-14.004, 1.0, 1.8061),  # 15
        (37.963, d16, None),
        (4509.489, 3.4, 1.7725),
        (-20.247, 0.9, None),
        (-15.178, 1.0, 1.80518),
        (-26.738, d20, None),  # 20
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
