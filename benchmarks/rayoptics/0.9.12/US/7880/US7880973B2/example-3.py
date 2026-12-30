"""Projection lens, 13 elements, focal length 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d10, d26
    1: (1.049, 0.297, 0.001757974),
    2: (1.045, 0.302, 0.00074132),
}


def rows(d8, d10, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (2.815, 0.561, 1.7292),  # 1
        (8.263, 0.01, None),
        (2.249, 0.148, 1.7725),
        (1.37, 0.378, None),
        (3.838, 0.126, 1.8061),  # 5
        (1.386, 0.519, None),
        (-2.598, 0.096, 1.8467),
        (3.262, d8, None),
        (-270.676, 0.364, 1.6968),
        (-2.378, d10, None),  # 10
        (3.144, 0.105, 1.8052),
        (1.401, 0.444, 1.7847),
        (0.0, 0.842, None),
        (0.0, 0.955, None),
        (116.062, 0.096, 1.7725),  # 15
        (1.91, 0.08, None),
        (41.372, 0.432, 1.5814),
        (-0.781, 0.207, 1.8467),
        (-2.108, 0.26, None),
        (32.236, 0.399, 1.497),  # 20
        (-1.664, 0.01, None),
        (3.28, 0.526, 1.603),
        (-2.054, 0.092, 1.7552),
        (-4.061, 0.52, None),
        (0.0, 1.881, 1.5163),  # 25
        (0.0, d26, None),  # 26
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
