"""Projection lens, 15 elements, 16 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (57.25, 3.0, 1.5168),  # 1
    (0.0, 1.16, None),
    (27.311, 1.2, 1.80518),
    (12.138, 4.07, None),
    (92.547, 1.2, 1.8061),  # 5
    (17.045, 3.74, None),
    (-36.388, 1.2, 1.8042),
    (30.503, 4.98, 1.6727),
    (-18.82, 2.58, None),
    (-13.913, 2.25, 1.72916),  # 10
    (-23.849, 0.2, None),
    (-52.994, 5.0, 1.80518),
    (-33.94, 0.34, None),
    (-54.078, 3.38, 1.48749),
    (-21.051, 27.52, None),  # 15
    (-103.355, 3.04, 1.697),
    (-29.361, 1.29, None),
    (65.511, 4.96, 1.497),
    (-20.364, 4.41, 1.8042),
    (55.62, 5.13, None),  # 20
    (42.848, 6.0, 1.5168),
    (-33.313, 0.2, None),
    (40.041, 1.4, 1.801),
    (16.566, 6.0, 1.48749),
    (-323.311, 34.0, None),  # 25
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),
    (0.0, 3.0, 1.48745),
    (0.0, 0.6505584, None),  # 29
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
