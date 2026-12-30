"""Zoom lens, 8 elements, 82 to 158 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (5.454, 16.747, 29.063879),
    2: (15.322, 6.819, 52.073676),
    3: (19.941, 1.0, 75.73268),
}


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (33.48, 4.3, 1.7425),  # 1
        (-115.645, 0.9, None),
        (-121.066, 1.0, 1.67741),
        (62.78, d4, None),
        (-28.888, 1.0, 1.51009),  # 5
        (-116.093, 9.3, None),
        (-91.771, 2.0, 1.64769),
        (-33.543, 0.5, None),
        (0.0, 4.0, None),
        (212.542, 2.63, 1.60881),  # 10
        (-18.976, 0.18, None),
        (-18.425, 0.8, 1.79504),
        (-39.416, d13, None),
        (-30.648, 1.3, 1.7985),
        (-19.102, 0.1, None),  # 15
        (-19.603, 0.8, 1.7545),
        (355.1, d17, None),  # 17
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
