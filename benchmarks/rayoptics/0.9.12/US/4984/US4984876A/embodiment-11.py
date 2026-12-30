"""Zoom lens, 8 elements, 22.2 to 9.2 mm, f/1.71 to 1.63. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d19
    1: (13.316, 2.7, 0.7213359),
    2: (8.211, 9.666, 0.7215198),
    3: (1.0, 13.743, 0.7216632),
}


def rows(d4, d8, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (25.974, 1.3, 1.84666),  # 1
        (16.978, 1.2, None),
        (19.394, 4.9, 1.713),
        (-119.47, d4, None),
        (-85.161, 0.9, 1.7725),  # 5
        (8.127, 1.5, None),
        (8.753, 2.4, 1.84666),
        (11.363, d8, None),
        (0.0, 1.6, None),
        (-84.542, 2.3, 1.7725),  # 10
        (-16.024, 0.1, None),
        (8.265, 2.9, 1.7725),
        (-273.002, 0.4, None),
        (-38.094, 3.5, 1.80518),
        (6.241, 1.0, None),  # 15
        (13.884, 2.9, 1.78831),
        (-27.012, 1.5, None),
        (0.0, 8.5, 1.5168),
        (0.0, d19, None),  # 19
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
