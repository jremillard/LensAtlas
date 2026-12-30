"""Zoom lens, 11 elements, 36.27 to 68.03 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d22
    1: (1.97, 16.6, 21.04),
    2: (7.28, 8.96, 23.65),
    3: (13.62, 1.2, 24.94),
}


def rows(d5, d11, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (36.916, 1.5, 1.80518),  # 1
        (23.954, 6.5, 1.56384),
        (75.072, 0.15, None),
        (23.851, 3.09, 1.5725),
        (39.138, d5, None),  # 5
        (320.73, 1.22, 1.72916),
        (15.548, 2.48, None),
        (35.614, 1.04, 1.7725),
        (17.147, 1.8, None),
        (17.181, 2.99, 1.72825),  # 10
        (41.151, d11, None),
        (0.0, 1.0, None),
        (12.391, 2.73, 1.51633),
        (486.828, 0.21, None),
        (44.548, 2.26, 1.51633),  # 15
        (-23.044, 0.89, None),
        (-16.082, 1.0, 1.7847),
        (-43.818, 6.15, None),
        (-155.375, 1.97, 1.54814),
        (-25.088, 4.16, None),  # 20
        (-8.256, 1.17, 1.7725),
        (-16.832, d22, None),  # 22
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
