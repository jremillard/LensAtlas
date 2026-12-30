"""Zoom lens, 17 elements, 7.72 to 116.43 mm, f/1.84 to 2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.39  # no value depends on it

POSITIONS = {  # d7, d15, d18, d36
    1: (1.5, 62.085, 1.4301, 1.006304),
    2: (41.8992, 15.3473, 7.7685, 1.015308),
    3: (60.7721, 3.243, 1.0, 1.034829),
}


def rows(d7, d15, d18, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (2755.385, 1.5, 1.83481),  # 1
        (65.124, 10.22, 1.618),
        (-390.892, 0.5, None),
        (81.069, 8.21, 1.43875),
        (-347.095, 0.5, None),  # 5
        (60.658, 6.34, 1.43875),
        (270.216, d7, None),
        (104.691, 1.5, 1.90366),
        (18.314, 3.84, None),
        (-121.299, 1.5, 1.713),  # 10
        (40.913, 0.5, None),
        (25.226, 3.51, 1.92286),
        (-434.161, 1.81, None),
        (-30.411, 1.5, 1.651),
        (71.954, d15, None),  # 15
        (-26.109, 1.5, 1.53172),
        (38.776, 1.75, 1.92286),
        (80.811, d18, None),
        (0.0, 0.8, 1.51633),
        (0.0, 0.5, None),  # 20
        (0.0, 0.5, None),
        (547.592, 3.08, 1.497),
        (-27.249, 0.5, None),
        (87.634, 2.82, 1.497),
        (-43.831, 0.5, None),  # 25
        (28.785, 4.21, 1.497),
        (-29.707, 1.5, 1.834),
        (112.292, 1.36, None),
        (16.508, 3.16, 1.43875),
        (46.203, 9.92, None),  # 30
        (18.96, 3.13, 1.72047),
        (9.5, 5.34, None),
        (14.05, 3.19, 1.48749),
        (-55.232, 11.11, None),
        (0.0, 2.7, 1.49782),  # 35
        (0.0, d36, None),  # 36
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
