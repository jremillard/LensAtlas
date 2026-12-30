"""Projection lens, 14 elements, 15.93 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (70.489, 3.0, 1.5168),  # 1
    (-260.316, 1.15, None),
    (36.942, 1.2, 1.80518),
    (12.782, 3.82, None),
    (154.147, 1.2, 1.80518),  # 5
    (18.891, 3.62, None),
    (-32.477, 1.73, 1.8042),
    (32.49, 5.0, 1.74077),
    (-18.951, 1.42, None),
    (-13.373, 1.4, 1.71736),  # 10
    (-22.882, 0.1, None),
    (-48.045, 5.7, 1.71736),
    (-19.558, 30.47, None),
    (232.465, 4.89, 1.51742),
    (-27.481, 1.39, None),  # 15
    (118.905, 6.0, 1.48749),
    (-18.003, 5.0, 1.8042),
    (54.195, 2.95, None),
    (39.606, 6.2, 1.48749),
    (-27.838, 0.2, None),  # 20
    (34.934, 1.4, 1.8061),
    (15.755, 6.3, 1.48749),
    (-323.311, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.66, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6434877, None),  # 27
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
