"""Zoom lens, 13 elements, 36.09 to 80.81 mm, f/4.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d21, d26
    1: (56.69, 2.18, 49.29583),
    2: (20.1, 16.92, 48.8012),
    3: (4.5, 32.9, 47.92754),
}


def rows(d10, d21, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (174.77, 2.77, 1.60311),  # 1
        (844.52, 0.15, None),
        (67.4, 1.28, 1.804),
        (25.75, 9.92, None),
        (665.52, 5.14, 1.63636),  # 5
        (-68.11, 0.3, None),
        (-67.87, 2.5, 1.804),
        (81.124, 1.57, None),
        (41.49, 4.29, 1.80518),
        (82.68, d10, None),  # 10
        (56.4, 4.76, 1.713),
        (-312.94, 0.09, None),
        (31.67, 3.74, 1.7725),
        (63.88, 2.6, None),
        (0.0, 0.3, None),  # 15
        (31.42, 3.08, 1.713),
        (65.06, 1.24, None),
        (721.92, 2.65, 1.84666),
        (21.51, 4.31, None),
        (152.39, 4.26, 1.762),  # 20
        (-56.91, d21, None),
        (-116.73, 1.4, 1.79952),
        (37.37, 1.8, 1.56732),
        (59.63, 2.78, None),
        (79.94, 3.66, 1.6668),  # 25
        (-83.61, d26, None),  # 26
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
