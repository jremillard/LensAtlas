"""Projection zoom lens, 17 elements, 1 to 1.33 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 0.05  # no value depends on it

POSITIONS = {  # d10, d14, d17, d21, d31, d35
    1: (0.754, 0.018, 1.603, 0.041, 0.171, 0.0004732359),
    2: (0.576, 0.281, 0.986, 0.47, 0.274, -0.002169209),
    3: (0.317, 0.018, 0.453, 1.231, 0.568, -0.008840639),
}


def rows(d10, d14, d17, d21, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (4.21, 0.9, 1.755),  # 1
        (11.142, 0.008, None),
        (3.955, 0.191, 1.618),
        (2.082, 0.835, None),
        (20.048, 0.133, 1.8052),  # 5
        (2.238, 0.418, None),
        (12.268, 0.114, 1.7292),
        (2.791, 0.548, None),
        (-4.099, 0.114, 1.497),
        (5.291, d10, None),  # 10
        (-13.127, 0.26, 1.834),
        (-4.194, 0.861, None),
        (7.963, 0.617, 1.6056),
        (-4.03, d14, None),
        (3.087, 0.756, 1.8052),  # 15
        (-3.085, 0.114, 1.8467),
        (2.87, d17, None),
        (-11.742, 0.095, 1.5174),
        (22.577, 0.008, None),
        (4.556, 0.336, 1.618),  # 20
        (-4.836, d21, None),
        (0.0, 0.515, None),
        (-7.361, 0.069, 1.5955),
        (1.894, 0.061, None),
        (4.988, 0.155, 1.7292),  # 25
        (-2.956, 0.113, None),
        (-1.131, 0.084, 1.8061),
        (5.907, 0.342, 1.4388),
        (-1.373, 0.171, None),
        (14.505, 0.46, 1.497),  # 30
        (-1.684, d31, None),
        (3.976, 0.428, 1.804),
        (-8.325, 0.883, None),
        (0.0, 1.309, 1.5163),
        (0.0, d35, None),  # 35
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
