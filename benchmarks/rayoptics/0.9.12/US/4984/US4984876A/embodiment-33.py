"""Zoom lens, 9 elements, 22.2 to 9.2 mm, f/1.68 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d20
    1: (13.359, 1.5, 0.09984254),
    2: (8.236, 8.319, 0.1002386),
    3: (1.0, 12.31, 0.1004447),
}


def rows(d4, d9, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (26.631, 1.3, 1.84666),  # 1
        (17.079, 1.2, None),
        (18.863, 5.5, 1.713),
        (-142.2, d4, None),
        (30.043, 0.9, 1.78831),  # 5
        (11.402, 2.2, None),
        (-13.585, 0.9, 1.717),
        (16.162, 2.2, 1.80518),
        (-71.183, d9, None),
        (0.0, 1.5, None),  # 10
        (-267.072, 1.9, 1.7725),
        (-17.205, 0.1, None),
        (8.284, 3.3, 1.7725),
        (-95.924, 0.35, None),
        (-30.68, 3.5, 1.80518),  # 15
        (6.119, 1.0, None),
        (15.508, 2.6, 1.78831),
        (-21.578, 1.5, None),
        (0.0, 8.5, 1.5168),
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
