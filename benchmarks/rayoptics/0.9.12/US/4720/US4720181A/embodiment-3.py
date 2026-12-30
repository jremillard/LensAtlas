"""Zoom lens, 16 elements, 8.6 to 50.4 mm, f/1.23 to 1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 0.43  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0, 24.712, 2.381, 5.32757),
    2: (14.425, 9.026, 4.643, 5.327042),
    3: (23.293, 2.8, 2.0, 5.327764),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (72.993, 1.6, 1.80518),  # 1
        (34.13, 7.95, 1.5168),
        (-194.563, 0.1, None),
        (34.699, 5.3, 1.691),
        (249.493, d5, None),  # 5
        (504.405, 0.9, 1.78831),
        (13.471, 3.55, None),
        (-18.299, 0.9, 1.717),
        (13.885, 3.55, 1.80518),
        (-150.996, d10, None),  # 10
        (-23.108, 0.9, 1.744),
        (-291.284, d12, None),
        (-79.623, 2.8, 1.67),
        (-23.19, 0.1, None),
        (55.63, 3.4, 1.67),  # 15
        (-55.63, 0.5, None),
        (0.0, 7.0, 1.5168),
        (0.0, 2.5, None),
        (0.0, 5.0, None),
        (23.362, 3.7, 1.691),  # 20
        (594.124, 3.1, None),
        (-23.426, 1.2, 1.80518),
        (-249.541, 4.5, None),
        (40.981, 3.9, 1.691),
        (-34.893, 1.29, None),  # 25
        (20.158, 1.0, 1.80518),
        (10.719, 4.6, None),
        (18.142, 3.4, 1.691),
        (-92.655, 5.0, None),
        (0.0, 4.0, 1.5168),  # 30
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
