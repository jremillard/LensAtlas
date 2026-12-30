"""Zoom lens, 14 elements, 1 to 10 mm, f/1.6 to 1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d11, d19, d29
    1: (0.19, 4.67, 3.14, 1.392269),
    2: (2.82, 1.67, 2.89, 2.013403),
    3: (4.57, 0.29, 3.14, 1.401181),
}


def rows(d5, d11, d19, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (12.083, 0.346, 1.80518),  # 1
        (5.692, 1.538, 1.60311),
        (-26.824, 0.038, None),
        (5.854, 0.653, 1.713),
        (15.975, d5, None),  # 5
        (9.28, 0.173, 1.883),
        (1.826, 0.685, None),
        (-2.629, 0.158, 1.6968),
        (2.658, 0.192, None),
        (3.057, 0.403, 1.84666),  # 10
        (145.551, d11, None),
        (-13.497, 0.134, 1.60311),
        (4.849, 0.192, None),
        (-10.238, 0.384, 1.60342),
        (-4.381, 0.288, None),  # 15
        (0.0, 0.288, None),
        (4.709, 0.961, 1.60342),
        (-2.543, 0.173, 1.7859),
        (-52.529, d19, None),
        (24.257, 0.576, 1.51633),  # 20
        (-5.63, 0.028, None),
        (10.997, 0.211, 1.80518),
        (3.332, 0.961, 1.48749),
        (-8.681, 0.028, None),
        (4.292, 0.576, 1.48749),  # 25
        (128.098, 0.769, None),
        (0.0, 0.384, 1.51633),
        (0.0, 3.846, 1.60342),
        (0.0, d29, None),  # 29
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
