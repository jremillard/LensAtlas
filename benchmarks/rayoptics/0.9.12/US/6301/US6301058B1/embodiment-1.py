"""Projection lens, 14 elements, 0.99489 to 1.0003 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d8, d14, d28
    1: (1e10, 1.419, 1.459, 0.3211461),
    2: (73.97, 1.437, 1.435, 0.3208091),
}


def rows(d8, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (3.263, 0.649, 1.713),  # 1
        (8.768, 0.013, None),
        (2.316, 0.112, 1.62041),
        (1.294, 0.519, None),
        (3.567, 0.099, 1.7725),  # 5
        (1.403, 0.469, None),
        (-4.008, 0.079, 1.84666),
        (2.764, d8, None),
        (-63.041, 0.265, 1.713),
        (-2.688, 0.01, None),  # 10
        (3.624, 0.228, 1.84666),
        (-73.945, 0.15, None),
        (-4.782, 0.082, 1.72342),
        (-8.705, d14, None),
        (1.329, 0.066, 1.84666),  # 15
        (1.027, 0.268, 1.48749),
        (-3.739, 0.06, None),
        (1.287, 0.056, 1.5168),
        (0.86, 0.474, None),
        (-1.032, 0.069, 1.84666),  # 20
        (2.471, 0.385, 1.48749),
        (-1.454, 0.01, None),
        (5.158, 0.412, 1.62041),
        (-1.811, 0.019, None),
        (3.683, 0.193, 1.84666),  # 25
        (0.0, 0.231, None),
        (0.0, 1.412, 1.51633),
        (0.0, d28, None),  # 28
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group4"] = None  # this program cannot calculate it
print(json.dumps(out))
