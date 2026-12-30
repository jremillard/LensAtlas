"""Zoom lens, 12 elements, 72.4 to 48.3 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d26
    1: (3.0, 27.918, 16.0, 7.823162),
    2: (19.734, 13.75, 23.0, 7.823006),
    3: (40.232, 2.5, 30.0, 7.822286),
}


def rows(d6, d12, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (316.464, 2.5, 1.62041),  # 1
        (51.034, 8.5, None),
        (-1109.915, 2.5, 1.62041),
        (65.867, 2.0, None),
        (63.217, 6.5, 1.70055),  # 5
        (617.791, d6, None),
        (54.458, 5.0, 1.6228),
        (-1107.003, 3.0, None),
        (74.844, 3.0, 1.80518),
        (33.417, 2.0, None),  # 10
        (38.958, 5.0, 1.6228),
        (-412.104, d12, None),
        (57.598, 6.0, 1.7552),
        (79.864, 5.0, None),
        (-1091.012, 3.0, 1.65446),  # 15
        (52.634, d16, None),
        (-81.266, 2.5, 1.65446),
        (160.749, 4.0, None),
        (-517.221, 8.0, 1.62041),
        (-48.41, 0.1, None),  # 20
        (129.16, 7.0, 1.62041),
        (-276.582, 0.1, None),
        (53.499, 7.0, 1.62041),
        (128.208, 5.0, None),
        (0.0, 40.0, 1.5168),  # 25
        (0.0, d26, None),  # 26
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
