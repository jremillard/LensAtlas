"""Projection zoom lens, 13 elements, 32.28 to 24.856 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d14, d21, d31
    1: (3.648, 8.292, 7.0, 0.044881),
    2: (10.129, 4.824, 7.3, 0.145675),
    3: (17.981, 1.7, 7.0, 0.231387),
}


def rows(d8, d14, d21, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (70.274, 1.9, 1.713),  # 1
        (23.767, 4.9, None),
        (283.526, 1.7, 1.713),
        (38.47, 4.8, None),
        (-91.051, 1.7, 1.713),  # 5
        (68.457, 0.9, None),
        (51.78, 4.6, 1.744),
        (-50.891, d8, None),
        (-55.047, 1.7, 1.76182),
        (78.453, 3.8, 1.713),  # 10
        (-40.154, 0.3, None),
        (34.181, 3.5, 1.713),
        (-533.561, 0.0, None),
        (0.0, d14, None),
        (0.0, 3.0, None),  # 15
        (31.585, 3.0, 1.76182),
        (-88.687, 1.2, 1.62041),
        (42.918, 0.5, None),
        (0.0, 3.8, None),
        (-83.988, 1.5, 1.84666),  # 20
        (39.9, d21, None),
        (63.188, 2.6, 1.84666),
        (25.353, 4.0, None),
        (136.107, 4.3, 1.4931),
        (-31.287, 0.24, None),  # 25
        (31.76, 5.5, 1.4931),
        (-82.575, 7.3, None),
        (0.0, 22.0, 1.5168),
        (0.0, 3.0, None),
        (0.0, 2.75, 1.50847),  # 30
        (0.0, d31, None),  # 31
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
