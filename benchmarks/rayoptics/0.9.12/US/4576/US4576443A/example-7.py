"""Zoom lens, 15 elements, 28.8 to 87.5 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d15, d28
    1: (1.25, 18.21, 6.64, 37.026431),
    2: (13.93, 9.08, 3.09, 47.416752),
    3: (24.47, 1.29, 0.34, 58.536255),
}


def rows(d5, d13, d15, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (251.817, 2.5, 1.80518),  # 1
        (70.839, 8.3, 1.6968),
        (-1432.462, 0.1, None),
        (49.303, 5.9, 1.7725),
        (159.668, d5, None),  # 5
        (305.904, 1.7, 1.83481),
        (20.346, 3.0, None),
        (54.502, 1.5, 1.804),
        (22.226, 4.97, None),
        (-47.744, 1.3, 1.804),  # 10
        (43.753, 0.15, None),
        (32.633, 3.8, 1.80518),
        (-64.889, d13, None),
        (32.019, 2.7, 1.6968),
        (225.209, d15, None),  # 15
        (23.217, 3.5, 1.804),
        (80.169, 2.1, None),
        (-59.197, 1.35, 1.80518),
        (64.327, 3.39, None),
        (42.686, 1.25, 1.8061),  # 20
        (16.544, 6.0, 1.48749),
        (-33.564, 4.97, None),
        (-317.279, 3.5, 1.58913),
        (-41.286, 3.29, None),
        (-17.272, 2.0, 1.83481),  # 25
        (-24.845, 0.1, None),
        (-84.627, 3.0, 1.58913),
        (-51.35, d28, None),  # 28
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
