"""Lens for inspection cameras, 35 mm f/2, example 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.496, 4.14, 1.603),  # 1
    (-84.046, 0.3, None),
    (13.842, 2.03, 1.85026),
    (18.344, 1.12, None),
    (17.83, 1.2, 1.62588),  # 5
    (9.35, 3.47, None),
    (0.0, 3.03, None),
    (-13.124, 4.5, 1.69895),
    (20.191, 6.17, 1.713),
    (-18.997, 0.3, None),  # 10
    (39.694, 2.21, 1.83481),
    (-89.77, 2.0, None),
    (108.598, 1.2, 1.68893),
    (12.702, 4.07, None),
    (-11.676, 1.2, 1.51633),  # 15
    (-18.599, 0.3, None),
    (36.934, 3.49, 1.8515),
    (-26.901, 15.33, None),
    (0.0, 0.75, 1.51633),
    (0.0, 1.004191, None),  # 20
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
out["f1"] = None  # this program cannot calculate it
print(json.dumps(out))
