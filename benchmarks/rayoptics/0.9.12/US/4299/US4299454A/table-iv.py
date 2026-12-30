"""Zoom lens, 15 elements, 25.5 to 125 mm, f/3.3 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d14, d18, d27
    1: (1.21, 29.85, 3.63, 13.92, 38.37375),
    2: (8.7, 22.03, 0.5, 6.6, 48.7246),
    3: (26.4, 4.89, 6.98, 0.03, 48.2474),
    4: (29.6, 1.7, 0.5, 0.5, 54.00705),
}


def rows(d6, d13, d14, d18, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (414.835, 3.5, 1.847),  # 1
        (50.369, 1.768, None),
        (52.721, 11.7, 1.743),
        (-203.797, 0.15, None),
        (41.688, 6.0, 1.806),  # 5
        (103.13, d6, None),
        (302.316, 2.0, 1.85),
        (14.793, 8.4, None),
        (-64.865, 2.0, 1.84),
        (44.117, 0.1, None),  # 10
        (28.093, 7.7, 1.739),
        (-19.503, 2.0, 1.651),
        (349.48, d13, None),
        (0.0, d14, None),
        (42.981, 1.2, 1.847),  # 15
        (26.354, 1.858, None),
        (31.399, 3.3, 1.79),
        (-199.096, d18, None),
        (38.676, 2.0, 1.862),
        (20.56, 4.5, 1.547),  # 20
        (-128.19, 8.039, None),
        (70.468, 2.5, 1.619),
        (25.194, 6.1, 1.488),
        (-132.809, 1.984, None),
        (2798.444, 2.5, 1.863),  # 25
        (21.735, 6.1, 1.482),
        (-70.988, d27, None),  # 27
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
