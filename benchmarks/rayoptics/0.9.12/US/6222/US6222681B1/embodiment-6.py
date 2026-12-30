"""Zoom lens, 9 elements, 4.8 to 13 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.24  # no value depends on it

POSITIONS = {  # d6, d11, d14, d17, d19
    1: (1.487, 9.339, 4.497, 1.009, 5.416852),
    2: (6.919, 3.906, 2.545, 2.961, 5.398686),
    3: (9.618, 1.207, 1.268, 4.238, 5.400353),
}


def rows(d6, d11, d14, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (38.817, 0.984, 1.81263),  # 1
        (18.976, 1.837, None),
        (45.334, 3.287, 1.62555),
        (-72.027, 0.2, None),
        (16.246, 2.875, 1.77621),  # 5
        (44.61, d6, None),
        (29.41, 0.709, 1.8393),
        (4.787, 2.332, None),
        (-11.969, 0.714, 1.71615),
        (8.904, 2.48, 1.85505),  # 10
        (-39.023, d11, None),
        (0.0, 1.68, None),
        (22.123, 2.117, 1.71615),
        (-20.195, d14, None),
        (11.861, 1.1, 1.85505),  # 15
        (4.902, 3.642, 1.62555),
        (-15.591, d17, None),
        (0.0, 4.21, 1.51872),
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
