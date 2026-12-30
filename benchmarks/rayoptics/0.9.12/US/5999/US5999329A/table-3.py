"""Zoom lens, 6 elements, 7.2 to 20.5 mm, f/3.98 to 6.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 7
EPD = 0.36  # no value depends on it

POSITIONS = {  # d2, d6, d11, d15
    1: (9.3325, 0.3, 3.3994, 1.0),
    2: (3.9603, 0.6453, 8.4263, 1.0),
    3: (1.35, 1.2136, 10.4683, 1.0),
}


def rows(d2, d6, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-25.7444, 0.8, 1.51872),  # 1
        (6.5605, d2, None),
        (10.2058, 1.2, 1.74794),
        (-14.0342, 0.1, None),
        (3.7122, 1.3, 1.48914),  # 5
        (18.3887, d6, None),
        (0.0, 1.0, None),
        (-12.4858, 0.8, 1.85504),
        (3.2281, 1.4, None),
        (82.582, 1.2, 1.48914),  # 10
        (-6.1375, d11, None),
        (-462.4788, 1.8, 1.73432),
        (-8.8696, 0.5, None),
        (0.0, 3.05, 1.51872),
        (0.0, d15, None),  # 15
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
