"""Zoom lens, 11 elements, 9.27 to 26.19 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d9, d11, d26
    1: (0.6, 0.8, 16.72, 3.398043),
    2: (9.176, 1.609, 7.335, 3.397762),
    3: (16.02, 0.8, 1.3, 3.397907),
}


def rows(d4, d9, d11, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (24.446, 2.0, 1.84666),  # 1
        (18.5611, 0.67, None),
        (19.6562, 8.0, 1.6968),
        (176.9296, d4, None),
        (28.5775, 0.9, 1.834),  # 5
        (9.4317, 4.3, None),
        (-19.1379, 0.9, 1.6968),
        (21.0, 1.6, 1.69895),
        (38.5204, d9, None),
        (30.6746, 2.4, 1.84666),  # 10
        (-82.4297, d11, None),
        (0.0, 2.0, None),
        (20.3769, 5.0385, 1.8061),
        (-33.2123, 0.44, None),
        (-20.3574, 1.0, 1.84666),  # 15
        (-105.5308, 5.4215, None),
        (-219.3635, 1.5, 1.80518),
        (17.914, 0.48, None),
        (25.7928, 3.8, 1.6968),
        (-20.9625, 0.15, None),  # 20
        (15.4959, 3.5, 1.6968),
        (166.0511, 4.1, None),
        (0.0, 5.5, 1.51633),
        (0.0, 1.21, None),
        (0.0, 0.6, 1.48749),  # 25
        (0.0, d26, None),  # 26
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
