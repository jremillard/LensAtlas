"""Zoom lens, 15 elements, 85 to 300.068 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d17, d26
    1: (2.86247, 81.89916, 10.0, 103.844094),
    2: (55.0739, 16.08578, 23.60195, 103.837793),
    3: (82.86247, 1.89916, 10.0, 103.8441),
}


def rows(d5, d10, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (851.29, 3.0, 1.71736),  # 1
        (134.7, 8.4, 1.58913),
        (-268.54, 0.1, None),
        (113.92, 5.13, 1.58913),
        (333.4378, d5, None),  # 5
        (-6363.2, 1.5, 1.713),
        (69.346, 5.5, None),
        (-84.582, 1.5, 1.713),
        (68.95, 3.85, 1.80518),
        (-862.78373, d10, None),  # 10
        (148.55, 4.79, 1.58913),
        (-100.85, 0.1, None),
        (121.4, 3.61, 1.58913),
        (-325.41, 0.1, None),
        (130.43, 5.93, 1.58913),  # 15
        (-81.763, 3.0, 1.80518),
        (434.73656, d17, None),
        (-76.892, 4.22, 1.5927),
        (-27.911, 1.4, 1.63854),
        (-2572.2, 4.99, None),  # 20
        (23.328, 4.66, 1.58913),
        (37.162, 2.27, None),
        (109.0, 1.6, 1.67003),
        (25.256, 5.72, None),
        (-134.89, 3.5, 1.51633),  # 25
        (-35.31517, d26, None),  # 26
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
