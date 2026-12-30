"""Zoom lens, 13 elements, 46.014 to 244.162 mm, f/4.5 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d21, d24
    1: (1.8, 22.229, 27.095, 25.436594),
    2: (42.056, 9.74, 14.942, 52.57481),
    3: (74.858, 2.19, 1.989, 62.585724),
}


def rows(d5, d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (92.406, 3.814, 1.48749),  # 1
        (731.888, 0.1, None),
        (70.141, 1.0, 1.8061),
        (45.673, 5.586, 1.48749),
        (400.081, d5, None),  # 5
        (58.88, 0.8, 1.7725),
        (20.907, 15.715, None),
        (34.344, 1.493, 1.75211),
        (62.884, d9, None),
        (0.0, 9.196, None),  # 10
        (-81.467, 0.8, 1.6968),
        (30.322, 0.874, None),
        (28.762, 3.0, 1.75211),
        (58.867, 9.43, None),
        (-815.151, 2.024, 1.48749),  # 15
        (-43.773, 2.521, None),
        (146.621, 0.7, 1.75211),
        (26.929, 4.01, 1.51823),
        (-48.488, 0.4, None),
        (31.674, 3.055, 1.497),  # 20
        (-134.875, d21, None),
        (230.497, 1.722, 1.84666),
        (-87.228, 0.81, 1.6968),
        (25.566, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
