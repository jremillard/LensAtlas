"""Endoscope objective with adjustable field curvature, example 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.075  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d10
    1: (15.0, 0.8, 0.2, 0.8),
    2: (4.0, 0.5, 0.689, 0.611),
    3: (4.0, 0.8, 0.5335, 0.4665),
    4: (4.0, 1.0, 0.445, 0.355),
}


def rows(d5, d7, d10):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.883),  # 1
        (0.936, 0.566, None),
        (-35.931, 0.4, 1.80518),
        (1.175, 1.201, 1.8044),
        (-3.212, d5, None),  # 5
        (7.978, 0.603, 1.8044),
        (-2.744, d7, None),
        (3.604, 0.4, 1.804),
        (1.299, 0.24, None),
        (0.0, d10, None),  # 10
        (3.874, 1.5, 1.71301),
        (-1.989, 0.45, 1.80518),
        (11.175, 0.1, None),
        (3.333, 1.2, 1.72917),
        (-8.808, 0.88, None),  # 15
        (0.0, 2.8, 1.5592),
        (0.0, 0.3, 1.51633),
        (0.0, 0.0, None),  # 18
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
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
print(json.dumps(out))
