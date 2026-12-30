"""Zoom lens, 13 elements, 25.5 to 124 mm, f/3.6 to 4.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d18, d25
    1: (1.0, 28.636, 27.353, 39.65071),
    2: (12.482, 16.261, 13.378, 53.63362),
    3: (37.39, 5.983, 2.061, 64.90949),
    4: (47.59, 0.874, 0.7, 66.35732),
}


def rows(d6, d13, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (169.45, 3.0, 1.805),  # 1
        (56.72, 0.41, None),
        (56.53, 12.6, 1.487),
        (-605.21, 0.1, None),
        (54.35, 6.9, 1.834),  # 5
        (151.66, d6, None),
        (95.83, 1.5, 1.834),
        (14.79, 7.53, None),
        (-65.44, 2.0, 1.835),
        (42.84, 0.2, None),  # 10
        (27.06, 15.72, 1.741),
        (-26.96, 1.53, 1.773),
        (-508.18, d13, None),
        (0.0, 2.05, None),
        (33.47, 1.5, 1.847),  # 15
        (25.18, 2.66, None),
        (32.36, 4.55, 1.487),
        (-58.18, d18, None),
        (38.94, 6.0, 1.564),
        (1862.11, 10.93, None),  # 20
        (94.6, 2.0, 1.85),
        (22.04, 11.5, 1.471),
        (-25.15, 1.94, None),
        (-21.83, 2.0, 1.62),
        (-47.4, d25, None),  # 25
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
