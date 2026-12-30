"""Zoom lens, 10 elements, 82 to 196 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d7, d9, d14, d18
    1: (2.1562, 4.1898, 24.9438, 22.0952, 43.0664),
    2: (23.7506, 2.719, 14.675, 12.2404, 64.6608),
    3: (39.4991, 8.8577, 2.8315, 2.1968, 80.4093),
}


def rows(d4, d7, d9, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (53.631, 2.2, 1.86074),  # 1
        (39.941, 0.5, None),
        (42.0, 6.0, 1.5186),
        (-253.597, d4, None),
        (-46.982, 1.5, 1.67003),  # 5
        (37.449, 3.0, 1.7552),
        (-154.003, d7, None),
        (-250.166, 2.0, 1.78797),
        (78.415, d9, None),
        (152.812, 3.0, 1.58267),  # 10
        (-37.057, 0.2, None),
        (50.036, 4.5, 1.56384),
        (-31.136, 1.7, 1.80458),
        (-354.68, d14, None),
        (-488.183, 3.0, 1.7847),  # 15
        (-46.681, 2.07, None),
        (-50.713, 1.5, 1.6935),
        (35.916, d18, None),  # 18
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
