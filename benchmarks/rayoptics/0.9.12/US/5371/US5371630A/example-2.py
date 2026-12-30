"""Zoom lens, 13 elements, 5.5 to 51 mm, f/1.2 to 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.28  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (0.8, 25.01, 1.34, 3.993712),
    2: (18.12, 3.75, 5.27, 3.996836),
    3: (22.83, 2.73, 1.59, 3.984007),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (48.256, 1.3, 1.84666),  # 1
        (27.396, 5.89, 1.60311),
        (669.507, 0.1, None),
        (26.958, 4.75, 1.6968),
        (75.727, d5, None),  # 5
        (27.699, 1.0, 1.804),
        (6.482, 3.84, None),
        (-19.95, 1.0, 1.7725),
        (23.984, 0.1, None),
        (14.127, 3.7, 1.84666),  # 10
        (68.467, d11, None),
        (-21.916, 1.0, 1.60397),
        (335.735, d13, None),
        (-453.143, 3.35, 1.7725),
        (-15.461, 0.1, None),  # 15
        (18.349, 2.7, 1.7725),
        (-156.922, 1.42, None),
        (-22.627, 1.0, 1.84666),
        (-146.286, 1.2, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 8.3, None),
        (11.599, 2.6, 1.53818),
        (-47.134, 0.1, None),
        (30.517, 0.8, 1.84666),
        (7.243, 1.55, None),  # 25
        (13.972, 1.51, 1.7725),
        (-45.354, 1.9, None),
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
