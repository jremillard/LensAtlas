"""Projection lens, 8 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.438, 0.21, 1.902),  # 1
    (13.638, 0.1, None),
    (1.566, 0.18, 1.5378),
    (0.489, 1.02, None),
    (-0.616, 0.16, 1.7618),  # 5
    (2.496, 0.01, None),
    (4.208, 0.19, 1.816),
    (-0.943, 0.02, None),
    (-2.951, 0.15, 1.618),
    (-1.037, 0.02, None),  # 10
    (15.519, 0.16, 1.7292),
    (-1.702, 1.4, None),
    (-10.268, 0.19, 1.7292),
    (-2.538, 0.02, None),
    (51.34, 0.2, 1.9027),  # 15
    (-3.022, 0.04, None),
    (0.0, 0.31, 1.5163),
    (0.0, 0.05, None),  # 18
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
