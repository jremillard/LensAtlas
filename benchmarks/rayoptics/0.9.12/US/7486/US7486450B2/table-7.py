"""Projection lens, 15 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.931, 3.0, 1.5168),  # 1
    (-4318.776, 1.15, None),
    (26.555, 1.2, 1.80518),
    (12.082, 3.97, None),
    (79.183, 1.2, 1.80518),  # 5
    (16.478, 3.45, None),
    (-52.074, 1.8, 1.8042),
    (32.306, 5.0, 1.71736),
    (-18.472, 0.95, None),
    (-14.276, 2.6, 1.5168),  # 10
    (104.858, 1.6, None),
    (91.621, 5.0, 1.58144),
    (-19.414, 0.2, None),
    (-25.821, 3.5, 1.5168),
    (-31.898, 26.11, None),  # 15
    (316.605, 5.0, 1.5168),
    (-31.354, 1.95, None),
    (74.983, 6.0, 1.5168),
    (-19.202, 5.0, 1.8042),
    (51.662, 1.83, None),  # 20
    (39.494, 6.0, 1.5168),
    (-29.476, 0.2, None),
    (42.479, 1.4, 1.8061),
    (16.297, 6.1, 1.5168),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6506972, None),  # 29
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
