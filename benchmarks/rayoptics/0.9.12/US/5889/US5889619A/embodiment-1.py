"""Zoom lens, 14 elements, 13 to 65 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.65  # no value depends on it

POSITIONS = {  # d5, d11, d14, d30
    1: (1.6, 59.09, 2.5, 0.0),
    2: (34.96, 20.22, 8.01, 0.0),
    3: (54.84, 2.77, 5.57, 0.0),
}


def rows(d5, d11, d14, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (148.499, 2.8, 1.8044),  # 1
        (59.726, 14.12, 1.48749),
        (-392.313, 0.15, None),
        (59.571, 11.79, 1.497),
        (1453.494, d5, None),  # 5
        (175.832, 1.8, 1.804),
        (18.85, 8.16, None),
        (-89.265, 1.5, 1.7725),
        (61.283, 0.7, None),
        (34.806, 5.0, 1.84666),  # 10
        (312.023, d11, None),
        (-30.091, 1.5, 1.60311),
        (355.513, 2.6, 1.7552),
        (-125.201, d14, None),
        (0.0, 1.0, None),  # 15
        (56.685, 3.35, 1.84666),
        (-112.151, 3.82, None),
        (-34.325, 1.8, 1.83481),
        (33.917, 1.37, None),
        (76.252, 4.07, 1.60311),  # 20
        (-47.887, 6.93, None),
        (49.581, 9.24, 1.497),
        (-31.487, 0.1, None),
        (42.989, 2.0, 1.84666),
        (21.276, 1.73, None),  # 25
        (23.986, 6.6, 1.62041),
        (-183.162, 19.55, None),
        (0.0, 30.0, 1.60342),
        (0.0, 16.2, 1.51633),
        (0.0, d30, None),  # 30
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
