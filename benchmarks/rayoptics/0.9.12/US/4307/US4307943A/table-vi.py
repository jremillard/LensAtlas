"""Zoom lens, 13 elements, 71.5 to 146.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (1.5, 22.89, 3.49, 39.02916),
    2: (14.45, 11.83, 1.6, 39.0468),
    3: (20.58, 1.0, 6.3, 39.1028),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (55.041, 2.5, 1.785),  # 1
        (36.225, 8.5, 1.51),
        (-246.043, 0.2, None),
        (86.032, 3.0, 1.51),
        (380.808, d5, None),  # 5
        (-192.163, 1.5, 1.658),
        (51.582, 2.56, None),
        (-63.0, 1.5, 1.691),
        (21.99, 3.6, 1.785),
        (67.93, d10, None),  # 10
        (54.447, 1.5, 1.785),
        (27.783, 5.5, 1.54),
        (-85.292, d13, None),
        (74.074, 2.5, 1.51),
        (-300.882, 0.2, None),  # 15
        (18.412, 5.0, 1.51),
        (153.597, 1.5, 1.806),
        (31.629, 2.25, None),
        (0.0, 26.614, None),
        (-13.655, 1.5, 1.773),  # 20
        (-23.408, 0.2, None),
        (93.578, 3.5, 1.673),
        (-139.289, d23, None),  # 23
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
