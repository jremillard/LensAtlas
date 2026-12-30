"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.724, 1.2, 1.84666),  # 1
    (14.336, 5.24, None),
    (130.907, 3.45, 1.8061),
    (-59.858, 0.2, None),
    (333.968, 1.2, 1.7725),  # 5
    (14.625, 3.14, None),
    (2099.863, 2.6, 1.80518),
    (32.924, 5.1, None),
    (264.362, 7.28, 1.58144),
    (-33.192, 2.77, None),  # 10
    (-17.025, 3.96, 1.48749),
    (-15.477, 0.24, None),
    (77.655, 4.0, 1.80518),
    (-135.794, 22.46, None),
    (-51.55, 4.25, 1.8042),  # 15
    (22.396, 5.05, 1.48749),
    (-33.897, 6.64, None),
    (35.133, 6.05, 1.48749),
    (-34.385, 0.2, None),
    (50.056, 1.2, 1.8061),  # 20
    (16.412, 7.15, 1.48749),
    (-90.173, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6411709, None),  # 26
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
