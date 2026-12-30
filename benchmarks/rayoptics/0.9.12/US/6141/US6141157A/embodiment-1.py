"""Zoom lens, 22 elements, 8.5 to 127.5 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 23
EPD = 0.42  # no value depends on it

POSITIONS = {  # d11, d19, d22, d43
    1: (0.56, 43.36, 6.06, 7.819978),
    2: (19.32, 21.84, 8.83, 7.814039),
    3: (31.98, 7.76, 10.25, 7.81708),
    4: (43.76, 2.75, 3.48, 7.820572),
    5: (45.04, 4.62, 0.33, 7.820257),
}


def rows(d11, d19, d22, d43):
    """Surfaces 1 to 43: radius (0 is flat), thickness, index."""
    return [
        (-246.104, 2.48, 1.81265),  # 1
        (146.21, 4.05, None),
        (228.984, 9.98, 1.49845),
        (-120.931, 0.02, 1.49375),
        (-204.283, 7.28, None),  # 5
        (151.904, 7.88, 1.43496),
        (-233.073, 0.15, None),
        (102.1, 7.44, 1.6052),
        (-1025.703, 0.15, None),
        (55.225, 5.35, 1.77621),  # 10
        (96.385, d11, None),
        (41.75, 0.89, 1.88814),
        (15.602, 5.58, None),
        (-45.024, 0.79, 1.82017),
        (29.861, 4.07, None),  # 15
        (31.483, 4.45, 1.85501),
        (-47.397, 0.67, None),
        (-31.095, 0.79, 1.77621),
        (163.033, d19, None),
        (-26.422, 0.89, 1.77621),  # 20
        (46.908, 2.58, 1.85501),
        (-289.101, d22, None),
        (0.0, 1.09, None),
        (176.473, 3.88, 1.51977),
        (-41.794, 0.2, None),  # 25
        (111.875, 2.7, 1.51977),
        (-178.082, 0.2, None),
        (68.69, 6.0, 1.51977),
        (-31.445, 1.29, 1.82017),
        (-205.464, 31.78, None),  # 30
        (64.608, 5.65, 1.48915),
        (-41.119, 0.2, None),
        (-82.277, 1.39, 1.83932),
        (30.253, 5.74, 1.50349),
        (-298.031, 0.2, None),  # 35
        (62.631, 6.75, 1.48915),
        (-25.714, 1.39, 1.83932),
        (-57.377, 0.2, None),
        (36.302, 4.5, 1.51314),
        (-603.859, 3.97, None),  # 40
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d43, None),  # 43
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
