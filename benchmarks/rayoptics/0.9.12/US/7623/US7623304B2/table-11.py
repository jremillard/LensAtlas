"""Projection lens, 13 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (24.636, 1.2, 1.84666),  # 1
    (13.94, 5.45, None),
    (169.366, 3.53, 1.72342),
    (-49.798, 0.2, None),
    (182.654, 1.2, 1.8042),  # 5
    (15.566, 3.36, None),
    (-103.632, 1.2, 1.834),
    (42.89, 5.84, None),
    (944.127, 3.82, 1.744),
    (-35.362, 3.24, None),  # 10
    (-16.204, 3.47, 1.48749),
    (-14.941, 0.2, None),
    (61.576, 3.3, 1.84666),
    (-226.495, 24.07, None),
    (-53.054, 1.2, 1.834),  # 15
    (21.605, 4.89, 1.48749),
    (-32.029, 8.49, None),
    (42.51, 5.56, 1.5168),
    (-31.794, 0.2, None),
    (44.583, 1.2, 1.801),  # 20
    (16.572, 6.93, 1.48749),
    (-127.515, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6391576, None),  # 26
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
