"""Zoom lens, 11 elements, 72.45 to 193 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d19
    1: (1.514, 24.038, 49.032595),
    2: (23.824, 13.117, 59.951532),
    3: (41.312, 1.2, 71.860736),
}


def rows(d3, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (89.814, 2.3, 1.7552),  # 1
        (44.87, 9.0, 1.62012),
        (-315.702, d3, None),
        (-361.172, 5.02, 1.7552),
        (-34.939, 1.5, 1.6516),  # 5
        (57.174, 5.1, None),
        (-38.884, 1.3, 1.6968),
        (-367.847, d8, None),
        (687.627, 7.05, 1.67003),
        (-25.677, 1.5, 1.7847),  # 10
        (-96.353, 0.68, None),
        (54.591, 4.0, 1.51633),
        (519.787, 0.39, None),
        (44.054, 4.0, 1.51742),
        (175.567, 34.17, None),  # 15
        (70.338, 3.0, 1.8061),
        (-370.425, 6.67, None),
        (-29.087, 1.2, 1.7725),
        (-105.273, d19, None),  # 19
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
