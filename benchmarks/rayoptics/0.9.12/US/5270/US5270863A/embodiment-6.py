"""Zoom lens, 6 elements, 10 to 20 mm, f/4 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.5  # no value depends on it

POSITIONS = {  # d4, d11, d13, d15
    1: (11.428, 3.177, 7.494, 1.159618),
    2: (6.195, 5.993, 9.911, 1.159537),
    3: (1.0, 5.757, 15.372, 1.159719),
}


def rows(d4, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (75.7823, 1.0, 1.7725),  # 1
        (7.8134, 3.1161, None),
        (9.1395, 1.9, 1.80518),
        (11.788, d4, None),
        (0.0, 1.0, None),  # 5
        (20.2183, 1.6, 1.7725),
        (-23.4407, 0.2, None),
        (9.0615, 2.0513, 1.7725),
        (59.6821, 0.5, None),
        (-52.6111, 3.7641, 1.80518),  # 10
        (5.7398, d11, None),
        (17.5525, 2.3, 1.51633),
        (-16.786, d13, None),
        (0.0, 0.6, 1.51633),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
