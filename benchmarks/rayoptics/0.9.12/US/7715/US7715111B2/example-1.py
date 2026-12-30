"""Zoom projection lens, 15 elements, focal length 1 to 1.316. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # d8, d13, d17, d19, d26, d30
    1: (0.412, 0.006, 0.838, 0.019, 0.006, 0.0004453483),
    2: (0.099, 0.237, 0.146, 0.593, 0.207, -0.0002997574),
}


def rows(d8, d13, d17, d19, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (1.787, 0.225, 1.8061),  # 1
        (5.808, 0.004, None),
        (2.013, 0.062, 1.4875),
        (0.879, 0.273, None),
        (7.377, 0.054, 1.4875),  # 5
        (0.994, 0.319, None),
        (-1.36, 0.059, 1.5317),
        (-10.868, d8, None),
        (-4.403, 0.056, 1.8052),
        (1.196, 0.335, 1.7015),  # 10
        (-1.804, 0.004, None),
        (1.501, 0.176, 1.7725),
        (-32.623, d13, None),
        (1.034, 0.175, 1.7283),
        (0.0, 0.027, None),  # 15
        (0.0, 0.04, 1.6889),
        (0.828, d17, None),
        (5.638, 0.048, 1.6204),
        (-5.638, d19, None),
        (3.348, 0.032, 1.4875),  # 20
        (1.183, 0.156, None),
        (-0.596, 0.041, 1.7174),
        (2.262, 0.227, 1.497),
        (-0.843, 0.004, None),
        (10.591, 0.181, 1.713),  # 25
        (-1.296, d26, None),
        (1.75, 0.165, 1.7859),
        (-8.02, 0.346, None),
        (0.0, 0.907, 1.5163),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
