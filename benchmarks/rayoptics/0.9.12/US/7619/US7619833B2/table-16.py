"""Projection lens, 14 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (48.494, 2.96, 1.7725),  # 1
    (161.848, 0.2, None),
    (30.909, 1.2, 1.834),
    (11.845, 4.86, None),
    (290.773, 1.2, 1.713),  # 5
    (21.069, 3.94, None),
    (-30.059, 2.14, 1.84666),
    (14.561, 8.7, 1.7552),
    (-29.191, 2.8, None),
    (160.197, 3.72, 1.80518),  # 10
    (-45.177, 4.19, None),
    (-20.693, 3.15, 1.48749),
    (-17.85, 21.12, None),
    (-128.543, 3.15, 1.713),
    (-24.836, 1.22, None),  # 15
    (-19.404, 1.0, 1.8042),
    (22.262, 5.49, 1.48749),
    (-30.362, 5.78, None),
    (63.456, 5.89, 1.48749),
    (-23.572, 0.2, None),  # 20
    (38.093, 1.2, 1.801),
    (17.206, 6.4, 1.48749),
    (-596.424, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6384702, None),  # 27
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
