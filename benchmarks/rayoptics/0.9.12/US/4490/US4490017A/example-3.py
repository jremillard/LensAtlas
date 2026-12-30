"""Zoom lens, 13 elements, 14.3 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.72  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (155.86, 2.0, 1.80518),  # 1
    (56.7, 7.62, 1.60311),
    (-387.38, 0.1, None),
    (51.387, 5.87, 1.713),
    (212.5, 0.93, None),  # 5
    (325.5, 1.2, 1.691),
    (18.982, 4.67, None),
    (-38.33, 1.2, 1.7725),
    (28.608, 1.45, None),
    (31.61, 3.43, 1.80518),  # 10
    (-271.441, 41.03, None),
    (-37.63, 1.2, 1.48749),
    (472.0, 1.42, None),
    (106.775, 4.16, 1.67),
    (-36.54, 5.07, None),  # 15
    (48.35, 2.88, 1.62041),
    (2100.0, 0.1, None),
    (19.75, 5.48, 1.62041),
    (640.0, 1.76, None),
    (-109.125, 1.2, 1.80518),  # 20
    (30.5, 15.0, None),
    (22.199, 1.6, 1.80518),
    (12.059, 4.84, None),
    (17.608, 5.06, 1.713),
    (-81.262, 13.902987, None),  # 25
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
