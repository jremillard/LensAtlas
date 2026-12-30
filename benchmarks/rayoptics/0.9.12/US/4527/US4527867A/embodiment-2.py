"""Zoom lens, 15 elements, 28.8 to 97 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d14, d19, d24, d26
    1: (33.439, 3.461, 15.078, 1.298, 45.12508),
    2: (12.311, 13.834, 9.892, 6.484, 45.12745),
    3: (0.94, 28.454, 2.582, 13.794, 45.13408),
}


def rows(d7, d14, d19, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (149.185, 3.7, 1.65844),  # 1
        (-791.524, 0.1, None),
        (111.059, 2.0, 1.713),
        (35.479, 6.6, None),
        (-278.744, 3.5, 1.84666),  # 5
        (-62.614, 1.7, 1.755),
        (63.443, d7, None),
        (88.653, 4.0, 1.755),
        (-57.429, 1.1, 1.84666),
        (369.859, 0.1, None),  # 10
        (64.117, 3.8, 1.5168),
        (-66.924, 0.1, None),
        (29.292, 3.1, 1.58913),
        (86.013, d14, None),
        (-787.6826, 1.0, 1.5168),  # 15
        (85.17, 1.9, None),
        (-35.626, 1.0, 1.6968),
        (19.359, 2.0, 1.80518),
        (41.92, d19, None),
        (249.057, 3.9, 1.744),  # 20
        (-33.688, 0.1, None),
        (93.889, 8.0, 1.58904),
        (-22.526, 1.1, 1.80518),
        (-312.252, d24, None),
        (-811.278, 2.5, 1.68893),  # 25
        (-100.888, d26, None),  # 26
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
