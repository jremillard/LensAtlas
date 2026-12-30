"""Zoom lens, 8 elements, 38.002 to 115 mm, f/4.28 to 10.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d7, d10, d16
    1: (0.35, 2.0, 2.26766, 8.91049, 7.088),
    2: (1.78561, 8.98372, 1.50702, 3.22697, 28.774),
    3: (2.11023, 13.09008, 1.1426, 0.95, 54.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.2252e-06, 5.9088e-08, 2.7236e-10, 4.5907e-13),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    10: (0.0, 9.2344e-05, 1.8561e-07, -6.8685e-09, 9.0798e-11),
    11: (0.0, 9.3383e-05, 5.0709e-07, -8.0068e-09, 9.0706e-12),
    15: (0.0, 1.4397e-05, -9.9242e-08, 1.2126e-09, 2.3789e-11),
}  # fmt: skip


def rows(d2, d4, d7, d10, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (14.4546, 3.05, 1.51633),  # 1
        (-671.8706, d2, None),
        (-62.6335, 1.0, 1.79952),
        (32.4674, d4, None),
        (-26.3881, 1.1382, 1.497),  # 5
        (-35.746, 0.7146, None),
        (0.0, d7, None),
        (16.9552, 5.673, 1.84666),
        (10.6607, 5.2733, 1.53996),
        (-17.7599, d10, None),  # 10
        (-14.1323, 0.5, 1.7725),
        (-44.7798, 0.1054, None),
        (-40.8798, 3.95, 1.80518),
        (-16.4958, 1.3147, None),
        (-12.8273, 1.5, 1.6968),  # 15
        (-248.8666, d16, None),  # 16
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
