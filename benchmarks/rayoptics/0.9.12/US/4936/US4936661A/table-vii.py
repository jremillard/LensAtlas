"""Zoom lens, 8 elements, 15.4 to 34.99 mm, f/3 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1
EPD = 0.77  # no value depends on it

POSITIONS = {  # d7, d13, d15
    1: (6.38, 0.39, 1.365703),
    2: (3.09, 8.78, 1.404666),
    3: (0.16, 25.83, 1.431957),
}


def rows(d7, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (-6.158, 0.76, 1.7479),  # 1
        (11.182, 3.2, 1.643),
        (-9.424, 0.01, None),
        (-124.66, 1.6, 1.7162),
        (-14.943, 0.01, None),  # 5
        (22.372, 2.2, 1.5498),
        (-21.169, d7, None),
        (-31.047, 1.8, 1.4891),
        (-13.987, 0.13, None),
        (-40.796, 0.57, 1.8083),  # 10
        (65.847, 5.75, None),
        (-9.6, 0.4, 1.8108),
        (-23.928, d13, None),
        (25.924, 2.28, 1.5187),
        (0.0, d15, None),  # 15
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
