"""Zoom lens, 14 elements, 51.5 to 195 mm, f/2.8 to 4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d15, d25
    1: (1.0, 46.933, 10.275, 38.9433),
    2: (13.397, 30.323, 5.303, 48.20294),
    3: (23.707, 14.94, 2.4, 56.57042),
    4: (29.111, 2.0, 0.5, 66.37871),
}


def rows(d5, d10, d15, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (94.324, 6.157, 1.517),  # 1
        (-225.278, 0.2, None),
        (107.461, 6.256, 1.487),
        (-125.129, 2.0, 1.847),
        (-998.95, d5, None),  # 5
        (-175.603, 1.5, 1.713),
        (42.006, 4.571, None),
        (-55.596, 2.0, 1.697),
        (38.48, 4.988, 1.847),
        (-2603.4, d10, None),  # 10
        (57.23, 5.338, 1.607),
        (-355.668, 0.2, None),
        (97.881, 7.895, 1.581),
        (-38.031, 1.5, 1.847),
        (383.703, d15, None),  # 15
        (26.072, 8.076, 1.517),
        (264.855, 11.774, None),
        (57.188, 2.581, 1.487),
        (157.667, 0.588, None),
        (132.141, 1.5, 1.786),  # 20
        (17.553, 0.559, None),
        (18.852, 6.418, 1.648),
        (-54.308, 2.694, None),
        (-20.096, 1.5, 1.8),
        (-96.886, d25, None),  # 25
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
