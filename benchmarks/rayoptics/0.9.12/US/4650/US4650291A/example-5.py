"""Zoom lens, 15 elements, 82.1 to 198.34 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d25
    1: (1.09, 14.28, 39.671147),
    2: (41.37, 7.99, 39.708123),
    3: (58.22, 1.64, 39.721329),
}


def rows(d3, d8, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (86.87, 2.6, 1.80518),  # 1
        (45.18, 9.3, 1.6393),
        (-366.55, d3, None),
        (-259.07, 1.45, 1.7725),
        (68.23, 2.35, None),  # 5
        (-49.04, 2.5, 1.7725),
        (26.78, 4.1, 1.84666),
        (154.59, d8, None),
        (765.88, 1.7, 1.64769),
        (33.84, 6.2, 1.58913),  # 10
        (-50.25, 1.5, None),
        (0.0, 1.83, None),
        (46.0, 6.0, 1.51633),
        (-53.01, 1.0, 1.72047),
        (-630.24, 0.15, None),  # 15
        (41.11, 3.8, 1.51633),
        (279.98, 10.87, None),
        (19.88, 2.0, 1.68893),
        (16.78, 22.62, None),
        (129.31, 1.8, 1.84666),  # 20
        (-410.45, 1.8, 1.7725),
        (37.9, 23.36, None),
        (45.78, 4.3, 1.618),
        (747.87, 1.1, 1.7552),
        (152.87, d25, None),  # 25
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
