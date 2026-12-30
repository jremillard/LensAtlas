"""Zoom lens, 13 elements, 36 to 102 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d24
    1: (1.57, 25.88, 56.694559),
    2: (8.89, 18.56, 62.14684),
    3: (23.5, 3.95, 70.342708),
}


def rows(d5, d11, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (94.075, 2.0, 1.80518),  # 1
        (47.054, 11.0, 1.64),
        (-395.19, 0.22, None),
        (61.818, 4.67, 1.64),
        (182.624, d5, None),  # 5
        (104.352, 1.45, 1.883),
        (26.817, 4.97, None),
        (-49.373, 1.39, 1.6968),
        (20.728, 2.03, None),
        (25.443, 3.0, 1.84666),  # 10
        (97.28, d11, None),
        (-59.292, 2.21, 1.51118),
        (-46.658, 0.28, None),
        (223.96, 2.42, 1.59551),
        (-64.805, 0.1, None),  # 15
        (24.003, 3.81, 1.80518),
        (154.889, 1.77, None),
        (-83.886, 2.0, 1.80518),
        (33.658, 5.35, None),
        (129.048, 0.96, 1.80518),  # 20
        (22.365, 5.57, 1.51633),
        (-31.991, 2.9, None),
        (-66.858, 2.35, 1.6398),
        (-36.275, d24, None),  # 24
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
