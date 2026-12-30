"""Zoom lens, 9 elements, 26.3 to 9.2 mm, f/1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (14.67, 2.0, 2.849849),
    2: (2.507, 15.208, 2.850325),
    3: (0.8, 15.856, 2.850398),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (27.544, 1.3, 1.80518),  # 1
        (17.067, 1.3, None),
        (18.586, 5.7, 1.691),
        (-133.219, d4, None),
        (17.832, 0.9, 1.7725),  # 5
        (9.572, 2.9, None),
        (-16.184, 0.9, 1.6935),
        (10.878, 2.6, 1.80518),
        (110.835, d9, None),
        (0.0, 1.5, None),  # 10
        (10.928, 3.1, 1.7725),
        (-138.397, 3.25, None),
        (-12.325, 3.9, 1.84666),
        (14.638, 0.8, None),
        (75.983, 3.0, 1.7725),  # 15
        (-13.42, 0.1, None),
        (13.24, 3.4, 1.7725),
        (-460.552, 3.0, None),
        (0.0, 8.6, 1.5168),
        (0.0, d20, None),  # 20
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
