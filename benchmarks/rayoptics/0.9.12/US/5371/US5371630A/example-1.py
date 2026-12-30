"""Zoom lens, 13 elements, 6.2 to 36 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.31  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (0.8, 16.57, 3.94, 4.49),
    2: (11.54, 4.36, 5.41, 4.49),
    3: (17.78, 2.21, 1.32, 4.49),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (57.369, 1.3, 1.84666),  # 1
        (28.678, 5.04, 1.60311),
        (-229.66, 0.1, None),
        (23.038, 3.68, 1.6968),
        (63.854, d5, None),  # 5
        (43.42, 1.0, 1.804),
        (7.099, 3.8, None),
        (-18.601, 1.0, 1.7725),
        (34.672, 0.1, None),
        (16.838, 2.31, 1.84666),  # 10
        (-205.737, d11, None),
        (-20.181, 1.0, 1.6),
        (247.278, d13, None),
        (0.0, 3.35, 1.7725),
        (-15.386, 0.1, None),  # 15
        (16.28, 2.38, 1.7725),
        (-243.152, 1.52, None),
        (-17.512, 1.0, 1.84666),
        (-108.58, 1.2, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 4.57, None),
        (18.667, 2.09, 1.77),
        (-34.751, 0.1, None),
        (29.852, 0.8, 1.84666),
        (7.512, 1.11, None),  # 25
        (15.462, 1.55, 1.7725),
        (-43.592, 1.9, None),
        (0.0, 4.7, 1.51633),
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
