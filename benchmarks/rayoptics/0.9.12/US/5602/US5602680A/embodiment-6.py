"""Zoom projection lens, 11 elements, 90 to 34.9 mm, f/11 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

POSITIONS = {  # d1, d4, d20, d22
    1: (1.0, 1.45, 34.65, -0.06231177),
    2: (10.26, 12.15, 14.68, -0.1119294),
    3: (2.98, 31.33, 2.79, -0.00224292),
}


def rows(d1, d4, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, d1, None),  # 1
        (-42.17, 1.02, 1.6968),
        (78.08, 1.6, 1.8052),
        (1424.7, d4, None),
        (59.3, 4.5, 1.5014),  # 5
        (-115.27, 0.3, None),
        (46.96, 2.8, 1.4866),
        (211.62, 0.85, None),
        (21.76, 9.14, 1.4565),
        (-196.2, 0.24, None),  # 10
        (19.28, 6.31, 1.4565),
        (-65.23, 3.36, 1.9135),
        (14.38, 2.73, None),
        (34.02, 7.42, 1.6734),
        (-14.17, 1.67, 1.9135),  # 15
        (-73.8, 5.21, None),
        (-17.11, 1.1, 1.755),
        (194.8, 1.34, None),
        (78.78, 5.5, 1.6734),
        (-40.85, d20, None),  # 20
        (0.0, 3.0, 1.5168),
        (0.0, d22, None),  # 22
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
