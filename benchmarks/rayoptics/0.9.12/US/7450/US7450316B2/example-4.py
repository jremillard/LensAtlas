"""Zoom lens, 10 elements, 5.08 to 48.74 mm, f/3.4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d9, d15, d17
    1: (0.7, 16.52, 3.66, 2.5),
    2: (8.42, 7.12, 12.2, 1.78),
    3: (18.16, 0.6, 21.5, 1.78),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.000285182, 9.57407e-06, -1.36789e-07, 7.34817e-10),
    6: (0.0, -0.000291913, 3.07861e-06, 1.0387e-07, 1.07178e-08),
    9: (0.0, -0.000276702, 3.13845e-06, -2.86578e-07, -1.69342e-11),
    11: (0.0, -0.000683725, -2.81656e-05, 9.31002e-07, -1.90767e-07),
    12: (0.0, 3.17353e-05, -2.97777e-05, 3.13349e-07, -1.12469e-07),
    16: (0.0, 0.000104065, -1.28593e-05, 5.59241e-08, 2.19119e-11),
    17: (0.0, 0.000328952, -3.14487e-05, 8.22975e-07, -1.11553e-08),
}  # fmt: skip


def rows(d4, d9, d15, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (23.493, 0.8, 1.92286),  # 1
        (17.925, 0.34, None),
        (20.098, 3.09, 1.7725),
        (1047.951, d4, None),
        (3318.714, 0.8, 1.883),  # 5
        (5.96, 3.03, None),
        (-91.391, 1.94, 1.94595),
        (-15.3, 0.7, 1.883),
        (-44.573, d9, None),
        (0.0, 0.1, None),  # 10
        (6.687, 2.64, 1.58913),
        (-13.045, 0.1, None),
        (5.392, 1.95, 1.603),
        (19.003, 0.44, 2.0033),
        (3.704, d15, None),  # 15
        (43.917, 2.37, 1.7433),
        (-16.386, d17, None),
        (-9.213, 0.98, 1.84666),
        (-9.266, 0.69, None),
        (0.0, 0.4, 1.54771),  # 20
        (0.0, 0.5, None),
        (0.0, 0.5, 1.51633),
        (0.0, 0.4, None),  # 23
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
