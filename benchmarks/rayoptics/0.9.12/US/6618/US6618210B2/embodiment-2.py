"""Zoom lens, 8 elements, 4.39 to 13.28 mm, f/2.8 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.22  # no value depends on it

POSITIONS = {  # object distance, d5, d13, d15
    1: (1e10, 15.85385, 4.32351, 1.5),
    2: (1e10, 6.54122, 1.85062, 6.89493),
    3: (1e10, 1.4, 3.96678, 15.29796),
    4: (100.0, 15.85385, 4.03823, 1.78528),
    5: (100.0, 6.54122, 1.3, 7.44555),
    6: (100.0, 1.4, 2.0, 17.26474),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (0.0, 0.0010487, -5.3327e-05, 7.6639e-06),
    13: (0.0, 0.0013444, 8.8157e-06, 1.2513e-06),
}  # fmt: skip


def rows(d5, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.0476, 2.6, 1.80518),  # 1
        (-19.431, 1.0, 1.51823),
        (3.395, 3.7624, None),
        (-33.9405, 1.8749, 1.8061),
        (-88.4233, d5, None),  # 5
        (0.0, 1.0, None),
        (9.7867, 1.9, 1.58913),
        (-24.5487, 0.1, None),
        (6.6104, 3.1, 1.51633),
        (-13.6455, 1.0, 1.801),  # 10
        (8.6857, 0.9, None),
        (-87.4306, 1.6, 1.58913),
        (55.1334, d13, None),
        (12.8217, 2.0, 1.48749),
        (-19.0137, d15, None),  # 15
        (0.0, 1.9, 1.54771),
        (0.0, 0.8, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.15, None),  # 19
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_6"] = focus(lens)
print(json.dumps(out))
