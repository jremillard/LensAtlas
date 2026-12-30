"""Projection lens, 12 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (30.929, 1.2, 1.80518),  # 1
    (14.147, 5.73, None),
    (-313.656, 3.36, 1.84666),
    (-38.384, 0.2, None),
    (-840.261, 1.2, 1.8042),  # 5
    (15.572, 10.36, None),
    (-1004.301, 3.29, 1.67003),
    (-38.728, 2.44, None),
    (-19.279, 3.88, 1.48749),
    (-15.404, 6.31, None),  # 10
    (49.4, 2.71, 1.84666),
    (256.725, 15.45, None),
    (-27.473, 2.18, 1.8061),
    (31.535, 0.65, None),
    (58.153, 5.25, 1.48749),  # 15
    (-24.976, 5.71, None),
    (42.779, 6.01, 1.48749),
    (-26.871, 0.2, None),
    (43.657, 1.2, 1.8061),
    (16.417, 7.23, 1.48749),  # 20
    (-91.036, 34.0, None),
    (-100.0, 3.0, 1.76182),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.633281, None),  # 25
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
