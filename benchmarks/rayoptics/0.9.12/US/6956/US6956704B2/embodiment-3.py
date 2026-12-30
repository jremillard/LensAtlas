"""Zoom lens, 26 elements, 9.35 to 897.6 mm, f/1.85 to 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 28
EPD = 0.47  # no value depends on it

POSITIONS = {  # d8, d18, d27, d49
    1: (3.861, 312.319, 3.017, 20.01547),
    2: (195.538, 7.753, 115.906, 19.887311),
}


def rows(d8, d18, d27, d49):
    """Surfaces 1 to 49: radius (0 is flat), thickness, index."""
    return [
        (833.435, 4.4, 1.8107),  # 1
        (233.343, 1.596, None),
        (233.343, 32.503, 1.43497),
        (-652.981, 29.0, None),
        (238.578, 25.663, 1.43497),  # 5
        (-1326.507, 0.25, None),
        (192.958, 17.1, 1.43986),
        (602.473, d8, None),
        (1054.327, 2.1, 1.88813),
        (72.155, 6.656, None),  # 10
        (-153.285, 2.05, 1.82016),
        (203.158, 4.732, None),
        (-88.674, 2.02, 1.72056),
        (53.209, 7.4, 1.855),
        (216.712, 0.2, None),  # 15
        (98.406, 9.235, 1.81643),
        (-111.663, 2.05, 1.8107),
        (94.76, d18, None),
        (-8293.655, 7.215, 1.57098),
        (-153.959, 0.2, None),  # 20
        (310.334, 2.3, 1.855),
        (112.681, 14.237, 1.49846),
        (-207.247, 0.2, None),
        (145.001, 9.246, 1.43986),
        (-607.512, 3.5, None),  # 25
        (202.953, 8.593, 1.43986),
        (-333.282, d27, None),
        (0.0, 9.5, None),
        (-65.747, 1.7, 1.77621),
        (54.053, 9.8, 1.81265),  # 30
        (-83.859, 1.7, 1.80644),
        (255.934, 20.36, None),
        (-79.77, 6.14, 1.51825),
        (-62.365, 11.7, None),
        (82.131, 6.55, 1.48915),  # 35
        (-127.86, 2.5, None),
        (557.303, 2.5, 1.88814),
        (44.291, 2.3, None),
        (45.222, 11.11, 1.51825),
        (-123.35, 2.5, None),  # 40
        (504.271, 2.5, 1.83931),
        (49.907, 15.4, 1.48915),
        (-88.068, 0.2, None),
        (69.848, 2.0, 1.83946),
        (42.159, 7.6, 1.52032),  # 45
        (-199.639, 0.0, None),
        (0.0, 21.54, 1.51825),
        (0.0, 33.0, 1.58565),
        (0.0, d49, None),  # 49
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
