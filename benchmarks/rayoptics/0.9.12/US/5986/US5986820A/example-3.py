"""Zoom lens, 21 elements, 8.5 to 127.5 mm, f/1.7 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 22
EPD = 0.42  # no value depends on it

POSITIONS = {  # d10, d18, d21, d42
    1: (1.11, 44.42, 6.2, 8.246125),
    2: (19.56, 23.18, 8.99, 8.247432),
    3: (31.96, 9.32, 10.45, 8.249246),
    4: (40.17, 3.39, 8.17, 8.231484),
    5: (44.67, 6.16, 0.9, 8.205932),
}


def rows(d10, d18, d21, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-243.48, 2.5, 1.81265),  # 1
        (150.43, 3.13, None),
        (229.76, 7.86, 1.43985),
        (-215.69, 7.33, None),
        (165.25, 10.3, 1.43985),  # 5
        (-156.97, 0.15, None),
        (91.92, 8.25, 1.6052),
        (-5448.23, 0.15, None),
        (53.54, 5.38, 1.77621),
        (88.04, d10, None),  # 10
        (51.26, 0.9, 1.88814),
        (16.17, 4.8, None),
        (-63.8, 0.8, 1.82017),
        (27.55, 4.03, None),
        (27.93, 4.2, 1.826),  # 15
        (-54.11, 0.75, None),
        (-30.52, 0.8, 1.77621),
        (124.76, d18, None),
        (-26.78, 0.9, 1.77621),
        (45.15, 2.47, 1.85501),  # 20
        (-318.46, d21, None),
        (0.0, 1.1, None),
        (177.68, 3.91, 1.51977),
        (-42.08, 0.2, None),
        (112.64, 2.72, 1.51977),  # 25
        (-179.3, 0.2, None),
        (69.16, 6.04, 1.51977),
        (-31.66, 1.3, 1.82017),
        (-206.87, 32.0, None),
        (65.05, 5.69, 1.48915),  # 30
        (-41.4, 0.2, None),
        (-82.84, 1.4, 1.83932),
        (30.46, 5.78, 1.50349),
        (-300.07, 0.2, None),
        (63.06, 6.8, 1.48915),  # 35
        (-25.89, 1.4, 1.83932),
        (-57.77, 0.2, None),
        (36.55, 4.53, 1.51314),
        (-607.99, 4.0, None),
        (0.0, 30.0, 1.60718),  # 40
        (0.0, 16.2, 1.51825),
        (0.0, d42, None),  # 42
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
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
