"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.036, 1.2, 1.8061),  # 1
    (14.995, 4.34, None),
    (67.902, 3.71, 1.702),
    (-71.504, 0.2, None),
    (41.502, 1.2, 1.8042),  # 5
    (13.945, 3.1, None),
    (824.499, 1.2, 1.8042),
    (23.579, 8.04, None),
    (214.283, 3.6, 1.51742),
    (-35.156, 2.26, None),  # 10
    (-18.543, 3.85, 1.48749),
    (-15.104, 0.2, None),
    (40.202, 3.01, 1.84666),
    (155.487, 18.77, None),
    (-27.788, 1.2, 1.8061),  # 15
    (26.727, 6.88, 1.48749),
    (-26.546, 1.08, None),
    (39.821, 5.77, 1.48749),
    (-30.496, 0.2, None),
    (57.481, 1.2, 1.834),  # 20
    (18.66, 6.48, 1.48749),
    (-114.639, 34.0, None),
    (35.0, 20.0, 1.5168),
    (0.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6521705, None),  # 26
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
