"""Zoom lens, 14 elements, 100 to 283 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20, d26
    1: (148.22, 6.54, 124.634406),
    2: (39.14, 47.79, 146.855778),
    3: (2.06, 86.35, 167.661098),
}


def rows(d10, d20, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (478.12, 14.77, 1.60311),  # 1
        (10315.69, 0.52, None),
        (253.12, 6.66, 1.804),
        (75.54, 30.67, None),
        (1101.72, 15.35, 1.63636),  # 5
        (-208.37, 2.41, None),
        (-185.42, 4.86, 1.816),
        (318.84, 3.26, None),
        (125.38, 10.71, 1.80518),
        (241.65, d10, None),  # 10
        (147.97, 12.56, 1.7725),
        (1194.62, 7.93, None),
        (98.74, 12.81, 1.713),
        (289.85, 0.46, None),
        (87.54, 11.65, 1.60311),  # 15
        (177.16, 5.13, None),
        (4281.04, 11.63, 1.84666),
        (61.8, 9.95, None),
        (309.96, 11.02, 1.7495),
        (-159.49, d20, None),  # 20
        (-505.79, 7.02, 1.59551),
        (-205.2, 6.9, 1.79952),
        (298.69, 4.39, None),
        (347.59, 2.76, 1.62588),
        (172.44, 8.36, 1.6398),  # 25
        (-376.97, d26, None),  # 26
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
