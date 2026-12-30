"""Zoom lens, 20 elements, 36 to 342 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d15, d27, d30, d38
    1: (1.57, 53.44, 8.77, 6.66, 38.65, 42.85207),
    2: (30.64, 26.7, 5.93, 34.07, 35.8, 42.83932),
    3: (54.42, 9.32, 1.19, 56.5, 31.37, 42.90873),
}


def rows(d5, d14, d15, d27, d30, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (88.76, 2.8, 1.80518),  # 1
        (64.0, 9.0, 1.43387),
        (-819.14, 0.1, None),
        (59.71, 7.5, 1.497),
        (183.17, d5, None),  # 5
        (134.55, 1.74, 1.883),
        (21.56, 7.66, None),
        (-68.02, 1.04, 1.883),
        (54.88, 2.59, 1.80518),
        (140.61, 0.17, None),  # 10
        (39.84, 6.52, 1.84666),
        (-47.93, 1.7, None),
        (-35.53, 1.19, 1.883),
        (162.61, d14, None),
        (0.0, d15, None),  # 15
        (100.45, 3.8, 1.51118),
        (-122.46, 0.1, None),
        (63.04, 3.79, 1.49388),
        (1925.58, 0.1, None),
        (43.21, 4.74, 1.48749),  # 20
        (157.89, 0.93, None),
        (147.32, 3.72, 1.84666),
        (35.13, 2.79, None),
        (163.08, 3.72, 1.51118),
        (-113.38, 0.09, None),  # 25
        (69.45, 3.72, 1.51118),
        (-523.22, d27, None),
        (-86.47, 2.6, 1.883),
        (80.0, 3.2, 1.80518),
        (-772.3, d30, None),  # 30
        (-1037.35, 6.0, 1.51118),
        (-39.64, 0.1, None),
        (85.9, 5.0, 1.51118),
        (-125.81, 3.5, None),
        (-43.92, 2.0, 1.8061),  # 35
        (47.35, 0.2, None),
        (52.59, 5.5, 1.50137),
        (-85.63, d38, None),  # 38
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
