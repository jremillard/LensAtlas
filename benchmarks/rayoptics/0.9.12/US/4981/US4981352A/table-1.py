"""Projection lens for three liquid crystal panels, with a prism behind it. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.049  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.44, 0.025, 1.80518),  # 1
    (-1.25, 0.143, None),
    (-1.01, 0.044, 1.7495),
    (1.01, 0.219, None),
    (-0.38, 0.04, 1.80518),  # 5
    (-2.89, 0.203, 1.60311),
    (-0.47, 0.006, None),
    (-3.56, 0.199, 1.51633),
    (-0.75, 0.006, None),
    (-38.7, 0.207, 1.51633),  # 10
    (-1.01, 0.006, None),
    (2.28, 0.178, 1.51633),
    (-2.28, 0.087, None),
    (-1.5, 1.05, 1.51633),
    (0.0, 0.3451278, None),  # 15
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
