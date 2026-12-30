"""Zoom lens, 8 elements, 25 to 12.3 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.61  # no value depends on it

POSITIONS = {  # d3, d6, d17
    1: (14.635, 3.0, 9.411816),
    2: (8.649, 13.476, 9.411557),
    3: (1.5, 19.631, 9.411496),
}


def rows(d3, d6, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (39.064, 1.2, 1.80518),  # 1
        (23.03, 4.1, 1.691),
        (-199.877, d3, None),
        (-51.773, 1.0, 1.6935),
        (8.957, 3.2, 1.80518),  # 5
        (16.871, d6, None),
        (0.0, 1.5, None),
        (14.1, 3.1, 1.713),
        (-42.404, 2.624, None),
        (-13.251, 4.931, 1.7552),  # 10
        (17.883, 1.611, None),
        (65.1, 4.466, 1.67),
        (-14.473, 0.1, None),
        (18.071, 4.001, 1.67),
        (-112.445, 2.0, None),  # 15
        (0.0, 3.0, 1.5168),
        (0.0, d17, None),  # 17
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
