"""Zoom lens, 13 elements, 5.97 to 56.3 mm, f/1.2 to 1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.3  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (1.04, 19.91, 6.41, 4.9),
    2: (21.42, 5.15, 0.8, 4.9),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (58.714, 1.5, 1.80518),  # 1
        (31.885, 8.33, 1.62299),
        (-561.306, 0.1, None),
        (27.06, 4.71, 1.713),
        (70.565, d5, None),  # 5
        (56.91, 1.2, 1.804),
        (7.862, 4.14, None),
        (-19.904, 1.2, 1.7725),
        (56.474, 0.1, None),
        (19.708, 1.85, 1.84666),  # 10
        (147.316, d11, None),
        (-22.49, 1.2, 1.6968),
        (-8188.535, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 3.8, None),  # 15
        (57.932, 4.7, 1.6968),
        (-19.997, 0.1, None),
        (25.08, 4.01, 1.53172),
        (-34.292, 0.96, None),
        (-19.041, 1.2, 1.84666),  # 20
        (512.251, 0.1, None),
        (11.544, 4.01, 1.48749),
        (34.25, 6.13, None),
        (12.509, 1.2, 1.6968),
        (6.594, 1.4, None),  # 25
        (10.893, 3.1, 1.48749),
        (-22.129, 1.0, None),
        (0.0, 4.7, 1.49782),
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
print(json.dumps(out))
