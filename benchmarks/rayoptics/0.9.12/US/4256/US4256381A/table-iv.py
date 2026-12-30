"""Zoom lens, 16 elements, 25.5 to 124 mm, f/3.4 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d19, d29
    1: (1.0, 17.58, 26.54, 39.32791),
    2: (9.53, 11.05, 13.26, 51.30488),
    3: (28.96, 5.68, 1.44, 54.53269),
    4: (34.31, 1.25, 1.53, 58.62938),
}


def rows(d6, d14, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (143.67, 3.0, 1.805),  # 1
        (45.42, 0.03, None),
        (45.12, 13.33, 1.487),
        (-417.52, 0.1, None),
        (43.91, 6.94, 1.868),  # 5
        (143.05, d6, None),
        (99.5, 2.0, 1.86),
        (-85.74, 1.5, 1.856),
        (12.47, 5.26, None),
        (-41.14, 2.0, 1.847),  # 10
        (36.97, 0.2, None),
        (23.01, 6.81, 1.711),
        (-13.81, 2.0, 1.836),
        (-91.05, d14, None),
        (0.0, 1.5, None),  # 15
        (29.03, 1.63, 1.847),
        (23.58, 3.32, None),
        (38.96, 4.55, 1.487),
        (-40.98, d19, None),
        (39.92, 6.0, 1.487),  # 20
        (-109.09, 0.5, None),
        (32.42, 8.48, 1.465),
        (-173.96, 2.0, 1.6),
        (29.36, 1.86, None),
        (54.84, 2.05, 1.835),  # 25
        (19.8, 11.48, 1.465),
        (-20.07, 0.79, None),
        (-18.95, 2.5, 1.835),
        (-34.13, d29, None),  # 29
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
