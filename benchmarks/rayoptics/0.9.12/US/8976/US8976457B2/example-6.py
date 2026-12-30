"""Projection zoom lens, 17 elements, 57.403 to 42.116 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d14, d16, d20, d41
    1: (41.328, 12.722, 3.699, 89.688, 0.831),
    2: (40.999, 56.138, 3.613, 46.688, 0.446),
    3: (41.091, 99.519, 3.828, 3.0, 0.202),
}


def rows(d9, d14, d16, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, None),  # 1
        (205.059, 10.699, 1.5168),
        (2013.045, 2.0, None),
        (148.722, 8.346, 1.6968),
        (75.045, 16.12, None),  # 5
        (3823.361, 6.868, 1.59282),
        (93.14, 13.882, None),
        (-191.387, 4.759, 1.497),
        (132.857, d9, None),
        (-464.969, 6.315, 1.64769),  # 10
        (146.752, 2.309, None),
        (155.089, 15.471, 1.7433),
        (-130.597, 49.054, None),
        (0.0, d14, None),
        (-94.956, 5.215, 1.57135),  # 15
        (227.221, d16, None),
        (632.475, 7.158, 1.497),
        (-130.306, 0.2, None),
        (202.454, 9.727, 1.497),
        (-120.848, d20, None),  # 20
        (0.0, 4.772, None),
        (-198.426, 3.29, 1.497),
        (83.286, 3.353, None),
        (85.864, 7.037, 1.8061),
        (-843.974, 66.625, None),  # 25
        (-66.126, 3.052, 1.883),
        (154.436, 2.918, None),
        (232.02, 7.939, 1.497),
        (-94.546, 0.702, None),
        (157.099, 12.178, 1.497),  # 30
        (-78.971, 0.7, None),
        (261.478, 3.839, 1.7859),
        (75.377, 3.109, None),
        (86.33, 10.207, 1.497),
        (-330.39, 0.7, None),  # 35
        (123.912, 7.459, 1.497),
        (-523.725, 19.0, None),
        (0.0, 116.5, 1.5168),
        (0.0, 5.0, None),
        (0.0, 3.0, 1.48749),  # 40
        (0.0, d41, None),  # 41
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
