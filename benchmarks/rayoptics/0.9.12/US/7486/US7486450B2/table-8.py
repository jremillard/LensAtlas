"""Projection lens, 15 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (58.957, 3.04, 1.5168),  # 1
    (-988.89, 1.14, None),
    (34.363, 1.2, 1.80518),
    (11.831, 4.01, None),
    (79.541, 1.2, 1.80518),  # 5
    (17.857, 3.53, None),
    (-41.517, 1.6, 1.8042),
    (40.347, 5.0, 1.71736),
    (-17.256, 0.97, None),
    (-13.865, 1.4, 1.5168),  # 10
    (92.438, 0.1, None),
    (60.711, 5.1, 1.58144),
    (-20.652, 2.0, None),
    (-19.416, 3.5, 1.5168),
    (-18.591, 25.98, None),  # 15
    (-2007.69, 5.0, 1.5168),
    (-33.991, 2.4, None),
    (57.339, 6.0, 1.5168),
    (-19.047, 5.0, 1.8042),
    (45.56, 2.2, None),  # 20
    (41.552, 6.0, 1.5168),
    (-26.131, 0.2, None),
    (41.611, 1.41, 1.8061),
    (16.337, 6.1, 1.5168),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6425225, None),  # 29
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
