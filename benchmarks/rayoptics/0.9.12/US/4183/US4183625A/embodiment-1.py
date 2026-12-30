"""Wide-angle lens, 14 elements, 100 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (170.588, 18.63, 1.60327),  # 1
    (377.203, 0.49, None),
    (145.875, 4.41, 1.80518),
    (62.5, 17.16, None),
    (107.843, 3.92, 1.78797),  # 5
    (61.52, 20.59, None),
    (369.304, 4.41, 1.80186),
    (107.843, 19.61, 1.53246),
    (-606.387, 0.49, None),
    (134.804, 3.92, 1.74443),  # 10
    (63.461, 16.67, None),
    (128.412, 29.9, 1.7495),
    (-61.765, 3.92, 1.48749),
    (147.059, 10.73, 1.74077),
    (-2237.872, 25.49, None),  # 15
    (-196.078, 4.41, 1.79504),
    (205.882, 19.61, 1.5168),
    (-100.0, 0.49, None),
    (-237.142, 3.92, 1.80537),
    (99.02, 21.08, 1.5168),  # 20
    (-91.313, 0.49, None),
    (2450.98, 15.69, 1.51823),
    (-145.8, 192.17384, None),  # 23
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
