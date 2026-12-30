"""Zoom lens, 13 elements, 36 to 131 mm, f/4.6 to 5.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d23, d29
    1: (1.2, 18.886, 4.197466),
    2: (22.4, 8.444, 24.724484),
    3: (37.06, 1.253, 60.691593),
}


def rows(d6, d23, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (-114.2995, 2.351, 1.834),  # 1
        (59.1085, 2.6106, None),
        (61.3886, 5.0, 1.60311),
        (-105.1551, 0.1804, None),
        (68.3659, 5.0, 1.58913),  # 5
        (-212.4572, d6, None),
        (-120.4624, 1.2, 1.7725),
        (24.6473, 0.5, None),
        (25.6237, 3.7799, 1.84666),
        (149.7744, 1.0, None),  # 10
        (0.0, 22.0, 1.51633),
        (0.0, 1.0, None),
        (0.0, 3.0, None),
        (35.6829, 3.0, 1.58913),
        (-52.6212, 1.0, None),  # 15
        (-23.1055, 1.5, 1.84666),
        (-79.9297, 2.9179, None),
        (-532.7957, 1.5, 1.84666),
        (57.0737, 1.0, None),
        (-224.2628, 2.5575, 1.66672),  # 20
        (-31.2066, 0.1, None),
        (82.3983, 3.5, 1.60729),
        (-32.2539, d23, None),
        (-208.5758, 4.5, 1.80518),
        (-33.5853, 0.1, None),  # 25
        (-62.7615, 1.8803, 1.7725),
        (111.4715, 6.8745, None),
        (-19.7307, 2.0501, 1.7725),
        (-340.4524, d29, None),  # 29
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
out["bf_1"] = None  # this program cannot calculate it
out["bf_2"] = None  # this program cannot calculate it
out["bf_3"] = None  # this program cannot calculate it
print(json.dumps(out))
