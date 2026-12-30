"""Telephoto lens, 13 elements, 780 mm, f/5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 6.0, 1.51633),  # 1
    (0.0, 1.5, None),
    (236.92597, 19.5, 1.43387),
    (-469.15176, 36.59, None),
    (134.37383, 15.67, 1.43387),  # 5
    (5816.64898, 2.17, None),
    (-817.64426, 5.9, 1.72916),
    (253.37464, 47.29, None),
    (79.58893, 12.15, 1.497),
    (224.55858, 1.23, None),  # 10
    (94.47835, 5.5, 1.734),
    (60.32167, 98.06, None),
    (482.85167, 3.03, 1.76182),
    (-153.68009, 2.0, 1.883),
    (114.10052, 50.39, None),  # 15
    (0.0, 15.92, None),
    (63.09136, 3.55, 1.51633),
    (-174.78037, 2.15, None),
    (207.07427, 2.66, 1.58267),
    (-88.48685, 1.3, 1.744),  # 20
    (47.49499, 51.32, None),
    (312.85056, 7.58, 1.74077),
    (-40.24751, 0.1, 1.63555),
    (-57.16762, 2.0, 1.762),
    (-1193.63059, 10.0, None),  # 25
    (0.0, 2.2, 1.51633),
    (0.0, 75.00421, None),  # 27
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
