"""Projection lens, 14 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d28
    1: (1.001, 0.718, 0.0004953302),
    2: (0.996, 0.723, 0.000301294),
}


def rows(d8, d10, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (2.861, 0.523, 1.804),  # 1
        (7.13, 0.01, None),
        (2.218, 0.147, 1.804),
        (1.368, 0.389, None),
        (3.624, 0.109, 1.7725),  # 5
        (1.316, 0.555, None),
        (-2.694, 0.092, 1.8467),
        (3.449, d8, None),
        (-33.619, 0.351, 1.7725),
        (-2.433, d10, None),  # 10
        (3.204, 0.084, 1.8052),
        (1.342, 0.419, 1.7552),
        (0.0, 0.66, None),
        (0.0, 0.858, None),
        (137.802, 0.164, 1.8467),  # 15
        (-2.371, 0.121, None),
        (-2.447, 0.084, 1.7495),
        (1.853, 0.104, None),
        (36.608, 0.368, 1.5814),
        (-0.788, 0.084, 1.8467),  # 20
        (-2.122, 0.532, None),
        (136.654, 0.381, 1.497),
        (-1.667, 0.01, None),
        (3.405, 0.512, 1.603),
        (-1.982, 0.095, 1.7847),  # 25
        (-4.027, 0.55, None),
        (0.0, 1.881, 1.5163),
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
print(json.dumps(out))
