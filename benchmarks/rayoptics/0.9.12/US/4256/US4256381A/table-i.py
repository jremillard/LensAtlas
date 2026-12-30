"""Zoom lens, 13 elements, 28.6 to 87 mm, f/2.9 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d16, d26
    1: (0.8, 15.3, 14.7, 43.17781),
    2: (10.4, 10.4, 10.3, 47.77969),
    3: (18.6, 6.5, 6.0, 51.99131),
    4: (29.2, 1.0, 0.8, 57.09159),
}


def rows(d6, d13, d16, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (878.67, 3.0, 1.805),  # 1
        (53.0, 1.8, None),
        (54.94, 8.7, 1.786),
        (-295.19, 0.15, None),
        (49.87, 4.3, 1.835),  # 5
        (100.18, d6, None),
        (83.91, 2.0, 1.85),
        (17.34, 4.8, None),
        (-116.1, 2.0, 1.835),
        (33.18, 0.2, None),  # 10
        (25.25, 11.54, 1.728),
        (-17.23, 1.5, 1.835),
        (-826.07, d13, None),
        (0.0, 1.0, None),
        (55.92, 2.23, 1.667),  # 15
        (1165.66, d16, None),
        (28.44, 4.79, 1.613),
        (-41.59, 0.79, None),
        (-28.11, 12.0, 1.593),
        (38.61, 2.68, None),  # 20
        (-145.85, 3.0, 1.835),
        (-31.12, 0.2, None),
        (51.53, 5.97, 1.573),
        (-23.68, 0.99, None),
        (-21.43, 1.6, 1.805),  # 25
        (-993.13, d26, None),  # 26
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
