"""Projection lens, 12 elements, 34.9 to 67.1 mm, f/8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d19, d23, d25
    1: (2.2, 8.9, 19.8, -8.40418e-05),
    2: (11.33, 4.55, 15.02, -7.062e-05),
    3: (20.54, 5.28, 5.08, -2.47639e-05),
}


def rows(d7, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (252.1, 1.8, 1.6815),  # 1
        (-21.54, 0.1, None),
        (266.58, 1.0, 1.7725),
        (39.62, 1.0, None),
        (-14.13, 1.0, 1.7545),  # 5
        (-62.59, 0.1, None),
        (0.0, d7, None),
        (28.58, 7.2, 1.4931),
        (-28.39, 1.9, None),
        (-18.11, 2.0, 1.8052),  # 10
        (-27.7, 0.2, None),
        (33.04, 7.2, 1.5891),
        (-35.49, 0.2, None),
        (21.61, 4.8, 1.5168),
        (550.73, 1.35, None),  # 15
        (-38.4, 3.1, 1.805),
        (15.77, 3.8, None),
        (43.83, 3.9, 1.6477),
        (-66.83, d19, None),
        (-21.92, 3.3, 1.7725),  # 20
        (40.93, 2.1, None),
        (36.98, 5.1, 1.6195),
        (-50.07, d23, None),
        (0.0, 3.0, 1.5168),
        (0.0, d25, None),  # 25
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
