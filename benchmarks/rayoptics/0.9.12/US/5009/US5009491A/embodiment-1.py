"""Zoom lens, 10 elements, 10.2 to 24.4 mm, f/1.62 to 1.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.51  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (25.914, 2.0, 0.9395935),
    2: (15.132, 7.473, 0.9398797),
    3: (2.8, 22.453, 0.9397263),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (-81.533, 1.3, 1.691),  # 1
        (15.335, 2.9, 1.80518),
        (32.059, d3, None),
        (268.96, 2.7, 1.691),
        (-29.224, 0.1, None),  # 5
        (19.339, 4.3, 1.691),
        (-35.812, 1.2, 1.80518),
        (36.605, d8, None),
        (0.0, 1.3, None),
        (8.536, 2.1, 1.805),  # 10
        (16.396, 0.8, None),
        (-87.972, 1.9, 1.7545),
        (7.867, 2.1, None),
        (-23.49, 1.5, 1.6935),
        (-11.883, 0.1, None),  # 15
        (18.4, 2.8, 1.72),
        (-26.163, 1.5, None),
        (0.0, 8.0, 1.45851),
        (0.0, d19, None),  # 19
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
