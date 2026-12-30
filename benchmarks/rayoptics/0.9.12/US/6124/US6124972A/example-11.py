"""Zoom lens, 13 elements, 35.97 to 101.72 mm, f/4.4 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d25
    1: (2.0, 19.5, 9.3, 40.093663),
    2: (11.8, 7.6, 8.18, 53.160622),
    3: (17.7, 1.5, 8.84, 58.621427),
}


def rows(d5, d13, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (107.93, 2.5, 1.80518),  # 1
        (48.11, 7.6, 1.51633),
        (-583.75, 0.2, None),
        (34.64, 5.9, 1.51633),
        (289.32, d5, None),  # 5
        (153.82, 1.5, 1.6968),
        (15.13, 5.2, None),
        (-64.57, 1.2, 1.6968),
        (46.43, 0.5, None),
        (26.72, 3.2, 1.84666),  # 10
        (351.36, 2.0, None),
        (-25.55, 1.2, 1.6968),
        (-47.49, d13, None),
        (0.0, 1.0, None),
        (27.73, 2.9, 1.6968),  # 15
        (-58.49, 0.2, None),
        (35.28, 3.7, 1.51633),
        (-18.24, 1.2, 1.834),
        (59.6, d19, None),
        (-79.17, 3.0, 1.6968),  # 20
        (-18.64, 0.2, None),
        (41.35, 2.8, 1.60311),
        (-142.91, 2.0, None),
        (-18.21, 1.2, 1.744),
        (279.13, d25, None),  # 25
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
