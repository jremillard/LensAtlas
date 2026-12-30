"""Zoom lens, 15 elements, 11.7 to 70 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.58  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (1.179, 25.878, 5.314, 17.5548),
    2: (16.62, 7.634, 8.116, 17.55176),
    3: (26.246, 4.812, 1.313, 17.55725),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (87.306, 2.0, 1.80518),  # 1
        (41.476, 9.5, 1.58913),
        (-263.894, 0.2, None),
        (36.012, 7.13, 1.58913),
        (152.692, d5, None),  # 5
        (114.316, 0.9, 1.6968),
        (14.623, 4.38, None),
        (-25.07, 0.75, 1.713),
        (18.793, 3.1, 1.80518),
        (393.796, d10, None),  # 10
        (-18.938, 0.9, 1.5168),
        (-83.031, d12, None),
        (-76.108, 2.65, 1.58913),
        (-25.077, 0.1, None),
        (68.383, 3.0, 1.5168),  # 15
        (-63.516, 3.52, None),
        (20.716, 4.35, 1.5168),
        (16099.513, 0.32, None),
        (47.542, 2.2, 1.5168),
        (92.715, 1.52, None),  # 20
        (-52.026, 1.1, 1.80518),
        (452.179, 10.35, None),
        (5545.522, 1.03, 1.80518),
        (19.999, 2.99, None),
        (47.672, 2.85, 1.713),  # 25
        (-27.883, 0.12, None),
        (17.299, 2.36, 1.713),
        (33.033, d28, None),  # 28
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
