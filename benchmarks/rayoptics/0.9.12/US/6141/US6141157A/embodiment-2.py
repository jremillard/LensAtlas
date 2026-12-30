"""Zoom lens, 24 elements, 8.5 to 153 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 25
EPD = 0.42  # no value depends on it

POSITIONS = {  # d11, d21, d24, d45
    1: (1.1, 50.85, 5.46, 7.895781),
    2: (21.9, 27.2, 8.31, 7.891214),
    3: (35.67, 11.62, 10.12, 7.891775),
    4: (48.62, 3.37, 5.41, 7.920144),
    5: (50.5, 5.55, 1.37, 7.906174),
}


def rows(d11, d21, d24, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (-211.327, 2.7, 1.76168),  # 1
        (165.094, 1.83, None),
        (223.938, 9.62, 1.49845),
        (-178.19, 7.32, None),
        (149.936, 11.41, 1.49845),  # 5
        (-161.649, 0.02, 1.49375),
        (-317.692, 0.15, None),
        (94.74, 7.45, 1.62032),
        (711.225, 0.15, None),
        (60.635, 5.63, 1.69979),  # 10
        (111.103, d11, None),
        (81.759, 0.75, 1.88814),
        (14.873, 5.17, None),
        (-116.24, 0.75, 1.82017),
        (36.597, 1.84, None),  # 15
        (-92.474, 5.75, 1.81265),
        (-12.362, 0.75, 1.82017),
        (136.216, 0.15, None),
        (32.019, 6.96, 1.55099),
        (-17.53, 0.8, 1.88814),  # 20
        (-38.546, d21, None),
        (-30.813, 0.9, 1.77621),
        (39.257, 3.72, 1.85501),
        (-2104.11, d24, None),
        (0.0, 1.0, None),  # 25
        (6999.999, 5.18, 1.70346),
        (-36.209, 0.15, None),
        (112.314, 4.09, 1.48915),
        (-135.734, 0.15, None),
        (101.384, 7.93, 1.48915),  # 30
        (-31.204, 1.5, 1.83932),
        (-300.454, 32.0, None),
        (61.993, 7.4, 1.48915),
        (-54.186, 0.15, None),
        (-29072.279, 1.5, 1.80811),  # 35
        (25.246, 6.53, 1.51977),
        (-191.343, 0.15, None),
        (125.243, 6.39, 1.48915),
        (-27.787, 1.6, 1.83932),
        (-193.034, 0.15, None),  # 40
        (66.721, 5.55, 1.48915),
        (-47.359, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d45, None),  # 45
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
