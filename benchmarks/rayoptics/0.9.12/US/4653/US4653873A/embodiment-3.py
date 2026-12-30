"""Zoom lens, 15 elements, 24.8 to 72.8 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d16, d21, d26
    1: (31.949, 3.708, 9.259, 41.583794),
    2: (12.018, 9.876, 5.946, 49.006085),
    3: (1.433, 19.311, 1.457, 59.788575),
}


def rows(d9, d16, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (95.222, 1.6, 1.66672),  # 1
        (35.025, 7.6, None),
        (188.753, 4.5, 1.6968),
        (-147.207, 0.1, None),
        (105.648, 1.4, 1.62041),  # 5
        (40.548, 5.1, None),
        (-191.182, 1.3, 1.755),
        (24.566, 5.5, 1.84666),
        (66.528, d9, None),
        (86.785, 2.3, 1.713),  # 10
        (-311.359, 0.1, None),
        (78.584, 0.9, 1.84666),
        (21.564, 5.0, 1.755),
        (541.895, 0.1, None),
        (29.638, 3.7, 1.62041),  # 15
        (-436.795, d16, None),
        (-103.359, 1.9, 1.84666),
        (-28.864, 0.9, 1.713),
        (62.037, 2.3, None),
        (-31.025, 0.9, 1.713),  # 20
        (1800.352, d21, None),
        (-157.739, 3.0, 1.713),
        (-24.981, 0.1, None),
        (104.923, 7.2, 1.58913),
        (-16.23, 1.1, 1.834),  # 25
        (-57.58, d26, None),  # 26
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
