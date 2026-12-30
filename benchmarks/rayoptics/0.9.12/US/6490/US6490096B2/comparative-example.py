"""Zoom lens, 21 elements, 8.998 to 161.964 mm, f/1.85 to 2.59. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 21
EPD = 0.45  # no value depends on it

POSITIONS = {  # d9, d17, d20, d41
    1: (0.92, 54.237, 4.002, 0.0269645),
    2: (51.751, 5.825, 1.583, 0.02563824),
}


def rows(d9, d17, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-333.03, 2.4, 1.81264),  # 1
        (114.17, 11.452, 1.49845),
        (-200.031, 0.12, None),
        (169.143, 6.041, 1.48915),
        (-900.354, 7.199, None),  # 5
        (107.31, 6.151, 1.64128),
        (726.623, 0.12, None),
        (68.649, 5.852, 1.80401),
        (166.76, d9, None),
        (79.506, 0.82, 1.83931),  # 10
        (14.848, 5.371, None),
        (-54.474, 0.82, 1.79195),
        (31.142, 2.462, None),
        (26.1, 4.937, 1.85504),
        (-34.829, 0.393, None),  # 15
        (-28.116, 0.82, 1.83945),
        (79.315, d17, None),
        (-29.148, 0.82, 1.79195),
        (44.223, 2.861, 1.85504),
        (-356.936, d20, None),  # 20
        (0.0, 1.61, None),
        (217.866, 5.0, 1.58565),
        (-31.664, 0.12, None),
        (166.92, 3.4, 1.59143),
        (-851.16, 0.12, None),  # 25
        (49.395, 7.1, 1.48915),
        (-30.778, 1.25, 1.83931),
        (-548.294, 34.0, None),
        (41.052, 6.1, 1.51978),
        (-54.994, 0.12, None),  # 30
        (57.503, 5.4, 1.48915),
        (-38.117, 1.3, 1.83945),
        (21.0, 2.16, None),
        (27.027, 9.6, 1.52033),
        (-20.69, 1.25, 1.83945),  # 35
        (-97.081, 0.2, None),
        (62.616, 6.27, 1.48915),
        (-28.477, 10.494, None),
        (0.0, 33.0, 1.58565),
        (0.0, 13.2, 1.51825),  # 40
        (0.0, d41, None),  # 41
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
