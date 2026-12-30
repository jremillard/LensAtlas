"""Zoom lens, 14 elements, 102.6 to 390.4 mm, f/4.6 to 6.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d19, d24
    1: (4.0, 57.822, 25.612, 38.334316),
    2: (43.092, 28.879, 15.463, 65.85793),
    3: (82.234, 4.201, 0.999, 103.436008),
}


def rows(d5, d9, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (157.857, 3.3, 1.7495),  # 1
        (88.7, 8.5, 1.4931),
        (-341.041, 0.2, None),
        (91.443, 4.998, 1.4931),
        (295.776, d5, None),  # 5
        (-107.238, 1.8, 1.713),
        (66.677, 5.207, None),
        (93.472, 2.989, 1.7552),
        (-622.96, d9, None),
        (-66.172, 1.7, 1.713),  # 10
        (52.843, 2.566, 1.58144),
        (105.077, 2.695, None),
        (1495.908, 2.8, 1.48749),
        (-46.707, 0.2, None),
        (75.764, 1.7, 1.84666),  # 15
        (37.959, 4.4, 1.5168),
        (-91.581, 0.2, None),
        (41.79, 4.311, 1.5168),
        (-91.503, d19, None),
        (135.341, 1.7, 1.7545),  # 20
        (31.936, 4.291, None),
        (-147.557, 4.5, 1.67339),
        (-21.2, 1.8, 1.713),
        (316.66, d24, None),  # 24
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
