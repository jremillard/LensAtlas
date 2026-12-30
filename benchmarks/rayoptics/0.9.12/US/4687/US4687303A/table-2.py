"""Zoom lens, 14 elements, 1 to 5.7 mm, f/1.2 to 1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d27
    1: (0.1413, 1.4503, 0.9106, 0.374, 0.8454839),
    2: (1.3573, 1.1726, 0.5219, 0.7627, 0.8447186),
    3: (2.5734, 0.296, 0.1332, 1.1514, 0.8399773),
}


def rows(d5, d10, d11, d16, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (8.8, 0.24, 1.80518),  # 1
        (3.75, 0.77, 1.60311),
        (-10.73, 0.02, None),
        (2.89, 0.35, 1.60311),
        (5.13, d5, None),  # 5
        (4.76, 0.12, 1.7725),
        (1.37, 0.43, None),
        (-1.7, 0.12, 1.7725),
        (1.68, 0.38, 1.84666),
        (80.91, d10, None),  # 10
        (0.0, d11, None),
        (21.3, 0.38, 1.7725),
        (-3.91, 0.02, None),
        (4.08, 0.54, 1.744),
        (-2.26, 0.12, 1.84666),  # 15
        (-7.56, d16, None),
        (-1.75, 0.12, 1.7725),
        (-5.72, 0.56, None),
        (0.0, 0.41, 1.72),
        (-2.28, 0.01, None),  # 20
        (-14.28, 0.38, 1.72),
        (-3.68, 0.01, None),
        (3.29, 0.41, 1.51633),
        (-1.69, 0.12, 1.84666),
        (-13.75, 0.24, None),  # 25
        (0.0, 0.65, 1.51633),
        (0.0, d27, None),  # 27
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
