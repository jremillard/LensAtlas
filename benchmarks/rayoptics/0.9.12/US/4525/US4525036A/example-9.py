"""Zoom lens, 14 elements, 1 to 5.952 mm, f/1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.129, 4.122, 0.426, 0.090927),
    2: (2.808, 1.054, 0.815, 0.090936),
    3: (3.952, 0.355, 0.37, 0.089546),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (12.398, 0.32, 1.80518),  # 1
        (5.779, 1.21, 1.51633),
        (-20.034, 0.02, None),
        (5.485, 0.74, 1.60311),
        (34.404, d5, None),  # 5
        (25.396, 0.15, 1.7725),
        (2.226, 0.53, None),
        (-2.763, 0.13, 1.6968),
        (2.763, 0.39, 1.84666),
        (-51.376, d10, None),  # 10
        (-3.216, 0.13, 1.6968),
        (-26.708, d12, None),
        (0.0, 0.16, None),
        (10.937, 0.61, 1.6968),
        (-3.502, 0.13, None),  # 15
        (3.624, 0.49, 1.6968),
        (-76.793, 0.31, None),
        (-3.317, 0.15, 1.80518),
        (-15.134, 0.02, None),
        (1.96, 0.61, 1.6968),  # 20
        (6.157, 0.41, None),
        (4.039, 0.15, 1.80518),
        (1.357, 0.42, None),
        (4.135, 0.43, 1.60311),
        (-4.67, 0.02, None),  # 25
        (2.195, 0.37, 1.6968),
        (7.16, 0.86, None),
        (0.0, 0.73, 1.51633),
        (0.0, d29, None),  # 29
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
