"""Mask projection lens 1:1, 173 mm, for alignment. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 173.5473  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-797.301, 5.0, 1.60342),  # 1
    (146.811, 5.928, None),
    (138.701, 13.0, 1.6779),
    (-253.719, 0.12, None),
    (295.785, 9.0, 1.6779),  # 5
    (-1048.386, 0.12, None),
    (106.192, 18.0, 1.6779),
    (384.833, 0.12, None),
    (80.414, 20.335, 1.51633),
    (-145.31, 11.764, 1.6393),  # 10
    (45.879, 15.855, None),
    (-337.179, 2.0, 1.6398),
    (87.582, 6.0, 1.6485),
    (-87.582, 2.0, 1.6398),
    (337.179, 15.855, None),  # 15
    (-45.879, 11.764, 1.6393),
    (145.31, 20.335, 1.51633),
    (-80.414, 0.12, None),
    (-384.833, 18.0, 1.6779),
    (-106.192, 0.12, None),  # 20
    (1048.386, 9.0, 1.6779),
    (-295.785, 0.12, None),
    (253.719, 13.0, 1.6779),
    (-138.701, 5.928, None),
    (-146.811, 5.0, 1.60342),  # 25
    (797.301, 173.5473, None),  # 26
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
