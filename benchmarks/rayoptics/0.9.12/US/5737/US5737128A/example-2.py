"""Zoom lens, 22 elements, 8.5 to 127.5 mm, f/1.7 to 2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 24
EPD = 0.43  # no value depends on it

POSITIONS = {  # d12, d20, d23, d44
    1: (0.8, 44.49, 6.2, 8.244641),
    2: (19.24, 23.25, 8.99, 8.240505),
    3: (31.64, 9.39, 10.45, 8.224608),
    4: (39.85, 3.47, 8.17, 8.147828),
    5: (44.35, 6.23, 0.9, 7.959225),
}


def rows(d12, d20, d23, d44):
    """Surfaces 1 to 44: radius (0 is flat), thickness, index."""
    return [
        (-255.551, 2.5, 1.74553),  # 1
        (116.017, 3.32, None),
        (159.478, 10.66, 1.43985),
        (-169.489, 5.96, None),
        (131.149, 2.2, 1.61669),  # 5
        (75.618, 0.02, None),
        (75.377, 12.37, 1.43985),
        (-525.485, 0.15, None),
        (93.787, 10.38, 1.6052),
        (-299.83, 0.15, None),  # 10
        (54.733, 5.4, 1.73234),
        (92.732, d12, None),
        (48.885, 0.98, 1.88814),
        (17.522, 4.68, None),
        (-53.332, 0.8, 1.82017),  # 15
        (25.118, 4.28, None),
        (28.654, 4.15, 1.826),
        (-53.487, 0.59, None),
        (-34.766, 0.8, 1.77621),
        (88.499, d20, None),  # 20
        (-27.616, 0.9, 1.77621),
        (43.086, 2.42, 1.85501),
        (-481.564, d23, None),
        (0.0, 1.1, None),
        (231.826, 3.56, 1.51977),  # 25
        (-46.618, 0.2, None),
        (168.01, 3.04, 1.51977),
        (-81.919, 0.2, None),
        (69.136, 6.07, 1.51977),
        (-30.903, 1.3, 1.82017),  # 30
        (-320.915, 32.0, None),
        (49.972, 6.3, 1.48915),
        (-48.901, 0.2, None),
        (-289.282, 1.4, 1.83932),
        (28.438, 6.0, 1.50349),  # 35
        (782.437, 0.2, None),
        (68.152, 6.91, 1.48915),
        (-25.893, 1.4, 1.83932),
        (-65.266, 0.2, None),
        (40.256, 4.43, 1.51314),  # 40
        (-609.03, 4.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d44, None),  # 44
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
