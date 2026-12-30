"""Zoom lens for a compact camera, 10 elements, 38.7923 to 110.516 mm, f/3.7 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d7, d10, d13, d19
    1: (2.6847, 5.9634, 1.2558, 14.0707, 9.4356),
    2: (15.2484, 1.507, 5.7123, 1.507, 52.51),
}


def rows(d3, d7, d10, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (61.001, 3.893, 1.5186),  # 1
        (-37.921, 1.507, 1.86074),
        (-66.6463, d3, None),
        (-23.2066, 1.256, 1.77279),
        (32.9037, 0.879, None),  # 5
        (25.9209, 1.884, 1.86074),
        (175.3307, d7, None),
        (0.0, 1.884, None),
        (60.9239, 1.758, 1.5186),
        (-39.3372, d10, None),  # 10
        (42.3682, 3.265, 1.5186),
        (-12.5805, 1.507, 1.80518),
        (-24.5112, d13, None),
        (-158.5445, 2.888, 1.80518),
        (-26.567, 1.322, None),  # 15
        (-37.6133, 1.381, 1.84042),
        (-302.2108, 4.078, None),
        (-14.9555, 1.507, 1.77279),
        (-191.2889, d19, None),  # 19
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
