"""Telephoto lens, 16 elements, 294.28 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 22
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.0, None),  # 1
    (0.0, 0.0, None),
    (130.284, 9.05, 1.497),
    (-356.376, 1.0, None),
    (112.132, 7.0, 1.497),  # 5
    (2019.924, 3.12, None),
    (-378.439, 2.5, 1.816),
    (443.781, 3.16, None),
    (84.662, 8.81, 1.497),
    (-2126.642, 2.26, None),  # 10
    (464.562, 2.08, 1.72916),
    (135.009, 17.92, None),
    (0.0, 0.0, None),
    (72.538, 2.0, 1.72916),
    (36.937, 7.8, 1.43875),  # 15
    (201.138, 1.44, None),
    (0.0, 2.5, None),
    (0.0, 16.52, None),
    (669.312, 2.46, 1.84666),
    (-146.217, 1.09, 1.816),  # 20
    (63.67, 26.14, None),
    (0.0, 1.26, None),
    (107.461, 1.0, 1.84666),
    (33.036, 3.9, 1.603),
    (-103.883, 6.71, None),  # 25
    (121.257, 4.0, 1.80518),
    (-39.538, 1.0, 1.755),
    (28.312, 4.4, None),
    (-69.204, 1.0, 1.816),
    (84.343, 3.5, None),  # 30
    (81.637, 2.68, 1.62004),
    (-88.059, 1.77, None),
    (57.133, 2.75, 1.54814),
    (-255.125, 47.850414, None),  # 34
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
