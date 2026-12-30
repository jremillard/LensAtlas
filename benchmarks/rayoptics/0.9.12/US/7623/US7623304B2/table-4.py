"""Projection lens, 13 elements, 15.94 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (23.162, 1.2, 1.84666),  # 1
    (14.229, 5.1, None),
    (91.351, 3.66, 1.8061),
    (-60.65, 0.2, None),
    (-419.942, 1.2, 1.7725),  # 5
    (14.998, 3.08, None),
    (429.105, 1.2, 1.6727),
    (29.908, 6.95, None),
    (1428.773, 6.4, 1.58144),
    (-29.755, 2.29, None),  # 10
    (-17.754, 3.39, 1.5168),
    (-15.855, 0.2, None),
    (72.581, 2.78, 1.80518),
    (-751.056, 22.75, None),
    (-44.06, 1.2, 1.8042),  # 15
    (23.373, 5.21, 1.48749),
    (-28.004, 6.35, None),
    (39.339, 10.0, 1.48749),
    (-31.348, 0.2, None),
    (44.042, 1.2, 1.8061),  # 20
    (16.48, 6.89, 1.48749),
    (-138.881, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6467231, None),  # 26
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
