"""Zoom lens, 7 elements, 5.09 to 19.21 mm, f/2.84 to 6.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.25  # no value depends on it

POSITIONS = {  # d4, d12, d14, d18
    1: (14.24, 4.67, 3.14, 0.415645),
    2: (5.69, 10.73, 2.4, 0.398798),
    3: (1.0, 20.21, 2.8, 0.335803),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.000665409, 2.19545e-05, -3.66287e-07, 2.36025e-09),
    2: (-0.463912, -0.00106486, -1.36362e-05, 1.46498e-06, -5.67865e-08),
    6: (-1.0, 0.000348355, 0.0, 0.0, 0.0),
    14: (-0.353781, 7.32041e-05, 1.44298e-05, -1.14533e-06, 2.56088e-08),
}  # fmt: skip


def rows(d4, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (22.351, 1.1, 1.858),  # 1
        (4.227, 2.06, None),
        (8.491, 1.65, 1.92286),
        (17.696, d4, None),
        (0.0, 0.0, None),  # 5
        (5.464, 1.39, 1.766),
        (48.725, 0.34, None),
        (6.197, 1.18, 1.51742),
        (31.379, 0.45, 1.92286),
        (4.018, 0.51, None),  # 10
        (38.236, 1.13, 1.80518),
        (-15.812, d12, None),
        (28.62, 1.54, 1.5147),
        (-21.925, d14, None),
        (0.0, 0.3, 1.51678),  # 15
        (0.0, 0.3, None),
        (0.0, 0.5, 1.51678),
        (0.0, d18, None),  # 18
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
