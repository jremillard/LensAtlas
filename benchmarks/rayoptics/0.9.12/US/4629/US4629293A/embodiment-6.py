"""Zoom lens, 16 elements, 8 to 64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (2.3623, 29.766, 1.3466, 19.999886),
    2: (19.731, 8.056, 5.688, 19.999755),
    3: (29.34, 2.788, 1.346, 20.000397),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (129.6607, 1.87, 1.80518),  # 1
        (44.1287, 13.0, 1.6516),
        (-149.8822, 0.15, None),
        (34.6072, 7.3, 1.6393),
        (80.9068, d5, None),  # 5
        (58.3741, 0.7, 1.72916),
        (14.3017, 5.5, None),
        (-18.8888, 0.7, 1.6968),
        (14.9872, 2.7, 1.84666),
        (53.0165, d10, None),  # 10
        (-18.2358, 1.2, 1.6968),
        (-52.8345, d12, None),
        (-74.8377, 3.2, 1.54072),
        (-22.4834, 0.1, None),
        (152.9197, 3.2, 1.54072),  # 15
        (-39.3445, 5.0, None),
        (0.0, 2.0, None),
        (39.652, 4.3, 1.6223),
        (-57.757, 1.15, None),
        (-29.316, 1.0, 1.80518),  # 20
        (-45.9397, 0.1, None),
        (24.0615, 2.8, 1.51633),
        (77.5326, 3.03, None),
        (-27.9904, 1.81, 1.80518),
        (28.3194, 4.3, None),  # 25
        (-93.637, 2.84, 1.51633),
        (-24.5049, 0.1, None),
        (-2112.8362, 4.3, 1.51633),
        (-19.4015, 0.1, None),
        (21.4312, 3.1, 1.51633),  # 30
        (122.3414, d31, None),  # 31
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
