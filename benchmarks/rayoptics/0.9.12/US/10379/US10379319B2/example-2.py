"""Zoom lens, 17 elements, 16.48 to 33.95 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.82  # no value depends on it

POSITIONS = {  # d8, d17, d22, d28, d30
    1: (28.797, 2.0, 7.292, 4.346, 18.068557),
    2: (9.141, 5.812, 3.48, 17.791, 18.47881),
    3: (0.5, 7.792, 1.5, 32.643, 18.059432),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.9125, -2.78056e-06, 3.66529e-09, -2.32659e-12, 7.29739e-16),
    2: (-0.8744, -1.66529e-06, 1.18889e-09, 5.12891e-12, -1.72885e-16),
    9: (0.0, -3.12858e-06, -1.15459e-09, 5.52871e-12, -7.23502e-15),
    21: (0.3639, -1.54769e-07, -2.66171e-08, 2.07963e-10, -5.54299e-13),
    25: (0.0, 1.15286e-05, 7.02471e-09, -1.60325e-11, -9.68792e-14),
    29: (0.0, 1.1224e-05, -4.41692e-08, 1.19461e-10, -1.22999e-13),
    30: (0.0, 1.62814e-05, -5.22346e-08, 1.25318e-10, -1.19716e-13),
}  # fmt: skip


def rows(d8, d17, d22, d28, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (73.35843, 2.0, 1.85135),  # 1
        (19.65231, 7.423, None),
        (60.85659, 2.0, 1.90043),
        (26.46067, 12.865, None),
        (-37.68469, 2.0, 1.49782),  # 5
        (319.60622, 0.15, None),
        (98.35638, 6.315, 2.001),
        (-91.84642, d8, None),
        (45.12179, 9.169, 1.58313),
        (-32.35918, 1.5, 1.6516),  # 10
        (-70.79534, 1.426, None),
        (116.3634, 1.5, 1.51742),
        (36.40999, 6.847, None),
        (27.7649, 1.5, 1.845),
        (21.11208, 12.352, 1.48749),  # 15
        (-40.48676, 1.5, 1.79173),
        (-63.27082, d17, None),
        (0.0, 3.5, None),
        (-209.12746, 1.5, 1.744),
        (27.47317, 3.887, 1.80244),  # 20
        (62.77212, 1.0, None),
        (0.0, d22, None),
        (26.82011, 7.501, 1.49782),
        (-55.69746, 1.5, 1.88202),
        (-89.72149, 0.15, None),  # 25
        (63.20031, 1.5, 1.90043),
        (19.07631, 7.703, 1.49782),
        (80.36061, d28, None),
        (-135.0, 5.077, 1.7725),
        (-44.25947, d30, None),  # 30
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
