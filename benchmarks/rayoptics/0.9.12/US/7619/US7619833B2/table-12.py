"""Projection lens, 14 elements, 16.03 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (54.992, 2.88, 1.744),  # 1
    (275.933, 0.2, None),
    (36.846, 1.2, 1.78472),
    (11.498, 5.32, None),
    (-778.005, 1.2, 1.618),  # 5
    (21.369, 8.99, None),
    (180.552, 1.61, 1.8061),
    (32.914, 2.21, None),
    (150.71, 4.5, 1.80518),
    (-28.576, 0.29, None),  # 10
    (359.364, 3.48, 1.8042),
    (-493.444, 4.76, None),
    (-22.617, 3.71, 1.5168),
    (-17.193, 19.86, None),
    (246.813, 3.91, 1.5168),  # 15
    (-20.415, 1.1, None),
    (-18.337, 1.23, 1.757),
    (20.339, 6.75, 1.5168),
    (-38.454, 2.38, None),
    (41.578, 6.23, 1.497),  # 20
    (-25.761, 0.2, None),
    (45.374, 1.2, 1.834),
    (15.607, 6.97, 1.5168),
    (-11535.271, 34.0, None),
    (-100.0, 3.0, 1.7725),  # 25
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6430037, None),  # 28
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
