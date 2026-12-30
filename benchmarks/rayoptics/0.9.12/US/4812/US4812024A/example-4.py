"""Zoom lens, 14 elements, 1 to 5.6 mm, f/1.4 to 1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1337, 2.2632, 0.2013, 0.754213),
    2: (2.1554, 0.3071, 0.1358, 0.754293),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (7.7546, 0.1343, 1.80518),  # 1
        (3.4413, 0.5908, 1.51633),
        (-9.5301, 0.0161, None),
        (2.7632, 0.3867, 1.60311),
        (11.2168, d5, None),  # 5
        (14.3049, 0.0859, 1.713),
        (1.2157, 0.3111, None),
        (-1.6307, 0.0859, 1.713),
        (1.6315, 0.2578, 1.84666),
        (-82.054, d10, None),  # 10
        (-2.373, 0.0967, 1.713),
        (-14.7996, d12, None),
        (12.7764, 0.419, 1.6968),
        (-2.0921, 0.1074, None),
        (0.0, 0.2149, None),  # 15
        (3.7329, 0.333, 1.65844),
        (-7.6025, 0.1448, None),
        (-2.3838, 0.1074, 1.80518),
        (-13.7788, 0.0161, None),
        (3.2163, 0.2363, 1.65844),  # 20
        (26.3335, 1.7188, None),
        (9.5453, 0.0859, 1.80518),
        (1.9093, 0.0654, None),
        (3.0351, 0.333, 1.56384),
        (-3.035, 0.0161, None),  # 25
        (2.1092, 0.3008, 1.51742),
        (-11.8616, 0.4297, None),
        (0.0, 0.5908, 1.51633),
        (0.0, d29, None),  # 29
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
print(json.dumps(out))
