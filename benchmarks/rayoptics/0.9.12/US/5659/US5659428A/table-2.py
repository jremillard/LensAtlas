"""Zoom lens, 13 elements, 102.5 to 390 mm, f/4.6 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d10, d18, d24
    1: (4.0, 52.632, 30.375, 39.465761),
    2: (65.5, 12.659, 8.848, 95.766082),
    3: (82.207, 3.801, 0.999, 112.474874),
}


def rows(d6, d10, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (130.023, 2.504, 1.85),  # 1
        (75.029, 0.1, None),
        (75.029, 8.008, 1.4931),
        (-224.26, 0.2, None),
        (73.713, 4.597, 1.48749),  # 5
        (139.197, d6, None),
        (-94.599, 1.401, 1.744),
        (44.699, 4.361, None),
        (51.142, 2.399, 1.7552),
        (-1371.384, d10, None),  # 10
        (-733.945, 1.498, 1.84666),
        (43.963, 2.7, None),
        (319.419, 3.006, 1.5927),
        (-80.974, 1.408, None),
        (75.821, 2.403, 1.51823),  # 15
        (-226.29, 0.1, None),
        (46.868, 4.497, 1.48749),
        (-56.861, d18, None),
        (196.053, 1.194, 1.7545),
        (33.838, 3.309, None),  # 20
        (-222.323, 3.205, 1.67339),
        (-28.596, 0.01, 1.514),
        (-28.596, 1.203, 1.6968),
        (422.978, d24, None),  # 24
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
