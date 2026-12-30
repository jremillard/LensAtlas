"""Endoscope objective with adjustable field curvature, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.062  # no value depends on it

POSITIONS = {  # object distance, d4, d7, d10
    1: (13.0, 0.8, 0.8, 0.8266),
    2: (4.0, 0.4, 0.619, 1.4076),
    3: (4.0, 0.7, 0.558, 1.1686),
    4: (4.0, 1.0, 0.435, 0.9916),
}


def rows(d4, d7, d10):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.883),  # 1
        (1.175, 0.42, None),
        (4.059, 1.18, 1.80518),
        (0.0, d4, None),
        (0.0, 0.04, None),  # 5
        (0.0, 1.2, 1.71301),
        (-2.128, d7, None),
        (0.0, 0.4, 1.80518),
        (2.784, 1.07, 1.71301),
        (-2.784, d10, None),  # 10
        (0.0, 3.0, 1.5592),
        (0.0, 0.0, None),  # 12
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
