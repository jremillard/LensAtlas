"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (56.346, 3.2, 1.48749),  # 1
    (-629.938, 0.2, None),
    (32.213, 1.2, 1.8042),
    (14.319, 3.75, None),
    (95.988, 1.2, 1.8042),  # 5
    (16.964, 3.49, None),
    (-92.076, 1.2, 1.8042),
    (25.965, 6.9, 1.6727),
    (-22.386, 2.69, None),
    (-15.853, 2.8, 1.80518),  # 10
    (-25.181, 2.68, None),
    (-44.259, 5.53, 1.64769),
    (-22.308, 23.88, None),
    (-208.291, 5.2, 1.48749),
    (-27.81, 4.78, None),  # 15
    (112.109, 4.84, 1.48749),
    (-19.103, 8.14, 1.8061),
    (74.225, 0.75, None),
    (47.892, 6.6, 1.58144),
    (-32.456, 0.2, None),  # 20
    (36.851, 1.4, 1.8042),
    (17.133, 5.95, 1.5168),
    (-387.173, 34.66, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.643472, None),  # 25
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
