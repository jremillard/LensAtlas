"""Zoom lens, 9 elements, 5.06 to 24.29 mm, f/3.09 to 4.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d10, d16, d18
    1: (0.73, 10.77, 2.74, 2.8),
    2: (3.64, 3.56, 9.08, 3.03),
    3: (13.26, 0.77, 10.02, 2.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 0.000202227, -8.03922e-06, 1.51641e-07, -1.06462e-09),
    6: (0.0, 3.98938e-05, 1.96692e-05, -1.68354e-06, 2.76679e-08),
    9: (-0.063, 2.07247e-05, -3.77371e-06, 2.63786e-07, 0.0),
    10: (-0.897, -0.000219314, -5.31018e-06, 3.15789e-07, 0.0),
    12: (0.0, -0.000935871, -1.13973e-05, -7.24228e-07, 1.19444e-07),
    13: (0.0, 0.000483658, -9.01954e-06, 1.55326e-07, 4.11169e-08),
    17: (0.0, 8.51281e-06, 9.83773e-06, -3.17684e-07, 5.22025e-09),
}  # fmt: skip


def rows(d4, d10, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (20.035, 0.8, 1.92286),  # 1
        (15.388, 0.21, None),
        (16.987, 3.1, 1.76802),
        (322.739, d4, None),
        (-67.042, 0.82, 1.883),  # 5
        (6.104, 2.63, None),
        (-553.055, 2.02, 2.0017),
        (-14.11, 0.17, None),
        (-11.468, 0.67, 1.816),
        (-48.428, d10, None),  # 10
        (0.0, 0.1, None),
        (5.592, 2.7, 1.58913),
        (-10.777, 0.1, None),
        (5.381, 1.39, 1.59201),
        (13.633, 0.8, 2.00069),  # 15
        (3.428, d16, None),
        (21.377, 2.07, 1.7433),
        (-23.467, d18, None),
        (0.0, 0.4, 1.54771),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, 1.51633),
        (0.0, 0.36, None),  # 22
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
