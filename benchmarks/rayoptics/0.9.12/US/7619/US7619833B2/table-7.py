"""Projection lens, 14 elements, 15.94 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (51.697, 3.31, 1.62041),  # 1
    (537.648, 0.2, None),
    (33.21, 1.2, 1.8042),
    (10.897, 5.09, None),
    (96.825, 1.2, 1.7725),  # 5
    (22.572, 4.12, None),
    (-43.615, 1.7, 1.8061),
    (13.83, 8.2, 1.757),
    (-59.539, 0.99, None),
    (139.654, 4.08, 1.80518),  # 10
    (-33.608, 4.08, None),
    (-18.909, 3.16, 1.5168),
    (-17.065, 22.05, None),
    (-66.49, 2.57, 1.5168),
    (-22.519, 2.28, None),  # 15
    (-16.191, 1.0, 1.8042),
    (23.233, 5.96, 1.56883),
    (-24.767, 1.44, None),
    (50.144, 6.39, 1.48749),
    (-22.444, 0.2, None),  # 20
    (41.598, 1.2, 1.8061),
    (15.968, 7.12, 1.56883),
    (694.277, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6270431, None),  # 27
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
