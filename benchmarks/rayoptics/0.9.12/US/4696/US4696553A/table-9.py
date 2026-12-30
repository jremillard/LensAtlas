"""Zoom lens, 13 elements, 1 to 6 mm, f/1.4 to 1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d15, d16, d25
    1: (0.07, 2.18, 0.02, 0.09, 2.143986),
    2: (1.14, 1.12, 1.08, 0.37, 1.863243),
    3: (2.17, 0.09, 2.11, 0.58, 1.658801),
}


def rows(d5, d10, d15, d16, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (8.655, 0.18, 1.80518),  # 1
        (3.697, 0.95, 1.51633),
        (-40.568, 0.01, None),
        (2.631, 0.56, 1.6968),
        (5.902, d5, None),  # 5
        (11.689, 0.09, 1.816),
        (1.381, 0.47, None),
        (-1.587, 0.09, 1.816),
        (5.293, 0.34, 1.92286),
        (-4.247, d10, None),  # 10
        (12.109, 0.31, 1.713),
        (-4.001, 0.01, None),
        (3.319, 0.55, 1.6968),
        (-2.042, 0.09, 1.84666),
        (-6.354, d15, None),  # 15
        (0.0, d16, None),
        (1.134, 0.2, 1.59551),
        (2.096, 0.01, None),
        (0.843, 0.2, 1.59551),
        (1.067, 0.13, None),  # 20
        (4.237, 0.09, 1.92286),
        (0.723, 0.23, None),
        (4.201, 0.27, 1.64769),
        (-1.51, -1.14, None),
        (0.0, d25, None),  # 25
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
