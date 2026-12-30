"""Telephoto lens, 13 elements, 300 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (150.817, 9.52, 1.497),  # 1
    (-243.416, 0.3, None),
    (52.898, 13.06, 1.43387),
    (666.583, 1.18, None),
    (-2219.802, 3.7, 1.834),  # 5
    (161.966, 28.07, None),
    (169.331, 7.21, 1.80518),
    (-54.247, 2.8, 1.72047),
    (42.934, 5.73, None),
    (-99.513, 2.2, 1.7725),  # 10
    (49.976, 4.17, 1.7552),
    (156.119, 4.0, None),
    (85.095, 6.0, 1.51633),
    (-67.519, 0.1, None),
    (66.155, 7.84, 1.54869),  # 15
    (-45.986, 2.2, 1.80518),
    (-786.383, 8.04, None),
    (-202.454, 2.96, 1.48749),
    (-89.236, 16.01, None),
    (-87.569, 2.1, 1.804),  # 20
    (64.485, 15.23, None),
    (81.82, 3.7, 1.80518),
    (2118.245, 84.839473, None),  # 23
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
