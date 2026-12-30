"""Projection lens, 14 elements, 15.95 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (29.623, 1.2, 1.834),  # 1
    (15.13, 4.79, None),
    (169.84, 2.77, 1.80518),
    (-50.405, 0.2, None),
    (-3436.423, 1.2, 1.8042),  # 5
    (14.444, 5.13, None),
    (-27.012, 1.4, 1.80518),
    (17.852, 7.98, 1.7495),
    (-31.098, 1.06, None),
    (268.532, 3.94, 1.80518),  # 10
    (-39.794, 3.03, None),
    (-21.097, 3.41, 1.497),
    (-17.958, 28.17, None),
    (-92.353, 4.59, 1.5168),
    (-21.593, 2.54, None),  # 15
    (-16.555, 1.01, 1.8061),
    (22.631, 6.1, 1.60342),
    (-29.459, 0.2, None),
    (43.811, 6.41, 1.497),
    (-23.607, 0.21, None),  # 20
    (42.444, 1.2, 1.834),
    (16.494, 7.29, 1.48749),
    (-145.343, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6239591, None),  # 27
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
