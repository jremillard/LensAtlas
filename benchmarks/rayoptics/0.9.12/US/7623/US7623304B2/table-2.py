"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (25.792, 1.2, 1.8061),  # 1
    (13.829, 5.81, None),
    (-4285.119, 3.35, 1.69895),
    (-42.912, 0.2, None),
    (294.832, 1.2, 1.8042),  # 5
    (17.116, 2.66, None),
    (300.909, 1.2, 1.713),
    (29.861, 6.66, None),
    (490.737, 3.86, 1.6968),
    (-31.639, 2.48, None),  # 10
    (-17.611, 3.53, 1.48749),
    (-15.388, 0.7, None),
    (49.513, 3.3, 1.76182),
    (219.927, 22.1, None),
    (-40.384, 3.46, 1.8061),  # 15
    (33.158, 0.5, None),
    (45.861, 4.28, 1.48749),
    (-27.318, 6.59, None),
    (35.756, 5.75, 1.48749),
    (-33.958, 0.2, None),  # 20
    (41.922, 1.2, 1.834),
    (16.18, 7.05, 1.48749),
    (-114.691, 34.0, None),
    (-100.0, 3.0, 1.78472),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6261261, None),  # 27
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
