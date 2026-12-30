"""Miniature camera lens, 7 elements, 5.51 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.28  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.041, 1.9, 1.6655),  # 1
    (-472.01, 1.03, None),
    (5.495, 2.23, 1.744),
    (2.185, 1.33, None),
    (12.444, 2.14, 1.7542),  # 5
    (-50.0, 0.2, None),
    (0.0, 0.35, None),
    (-5.939, 0.87, 1.7552),
    (6.493, 1.91, 1.6204),
    (-3.965, 0.2, None),  # 10
    (187.746, 1.56, 1.6204),
    (-7.226, 0.2, None),
    (10.787, 1.37, 1.6204),
    (50.0, 5.16, None),
    (0.0, 0.4, 1.5163),  # 15
    (0.0, 0.15, None),  # 16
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
