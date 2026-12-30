"""Zoom lens, 17 elements, 80.5 to 197.1 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d14, d19, d32
    1: (3.974, 13.626, 29.967, 13.215, 41.393724),
    2: (28.658, 8.775, 19.22, 4.13, 41.39504),
    3: (44.6, 8.25, 2.22, 5.708, 41.396111),
}


def rows(d5, d12, d14, d19, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (231.8024, 6.83, 1.43875),  # 1
        (-386.4399, 0.1, None),
        (83.5136, 2.75, 1.72825),
        (57.7648, 11.874, 1.497),
        (1495.9827, d5, None),  # 5
        (-393.6668, 1.7, 1.7725),
        (104.0273, 1.559, None),
        (236.4773, 1.9, 1.72),
        (47.3727, 8.215, 1.84666),
        (-139.3884, 0.171, None),  # 10
        (-253.2278, 1.65, 1.72),
        (65.5645, d12, None),
        (-58.4701, 1.85, 1.8061),
        (-2555.6892, d14, None),
        (-1749.6782, 3.438, 1.741),  # 15
        (-113.581, 0.12, None),
        (91.7362, 7.453, 1.497),
        (-58.7132, 1.9, 1.7847),
        (-254.2326, d19, None),
        (0.0, 1.58, None),  # 20
        (65.6537, 6.721, 1.7725),
        (863.4343, 25.361, None),
        (-186.97, 2.0, 1.64769),
        (41.3985, 0.12, None),
        (29.3362, 4.49, 1.497),  # 25
        (73.4259, 11.665, None),
        (71.331, 3.911, 1.80518),
        (-675.8988, 16.93, None),
        (-23.6979, 1.551, 1.64769),
        (-65.823, 0.12, None),  # 30
        (109.9586, 3.268, 1.801),
        (-221.3749, d32, None),  # 32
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
