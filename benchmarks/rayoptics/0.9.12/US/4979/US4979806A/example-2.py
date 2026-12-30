"""Projection lens, 12 elements, 34.9 to 67.1 mm, f/8.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d19, d23, d25
    1: (2.2, 8.9, 20.52, -0.0002072132),
    2: (11.57, 4.77, 15.28, 6.80647e-05),
    3: (20.86, 5.8, 4.96, 4.8902e-05),
}


def rows(d7, d19, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.8, 1.721),  # 1
        (-20.59, 0.1, None),
        (0.0, 1.0, 1.781),
        (44.78, 1.0, None),
        (-13.52, 1.0, 1.717),  # 5
        (-57.41, 0.1, None),
        (0.0, d7, None),
        (28.57, 7.2, 1.4931),
        (-28.57, 2.0, None),
        (-18.11, 2.0, 1.8052),  # 10
        (-28.0, 0.2, None),
        (34.78, 7.2, 1.5891),
        (-34.78, 0.2, None),
        (22.12, 4.8, 1.5168),
        (230.5, 1.5, None),  # 15
        (-38.3, 3.1, 1.805),
        (16.3, 3.8, None),
        (49.46, 3.9, 1.6477),
        (-49.46, d19, None),
        (-23.61, 3.3, 1.7725),  # 20
        (40.85, 2.1, None),
        (35.33, 5.1, 1.6195),
        (-62.93, d23, None),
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
