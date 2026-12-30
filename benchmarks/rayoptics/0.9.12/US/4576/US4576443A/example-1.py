"""Zoom lens, 15 elements, 36 to 102 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d28
    1: (1.25, 27.26, 38.317551),
    2: (16.44, 12.07, 47.18917),
    3: (25.09, 3.42, 47.942027),
}


def rows(d5, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (85.143, 2.0, 1.80518),  # 1
        (41.886, 8.85, 1.6968),
        (229.732, 0.1, None),
        (62.19, 5.3, 1.757),
        (277.99, d5, None),  # 5
        (427.087, 1.7, 1.83481),
        (27.735, 2.44, None),
        (61.156, 1.5, 1.7725),
        (20.255, 5.8, None),
        (-44.13, 1.3, 1.6968),  # 10
        (230.412, 0.1, None),
        (41.403, 3.3, 1.80518),
        (-118.528, d13, None),
        (33.559, 3.25, 1.8061),
        (268.636, 0.1, None),  # 15
        (24.53, 3.25, 1.757),
        (66.6, 2.0, None),
        (-135.829, 1.35, 1.84666),
        (44.567, 4.5, None),
        (54.864, 1.25, 1.8061),  # 20
        (17.408, 5.5, 1.48749),
        (-50.704, 5.54, None),
        (-127.75, 3.9, 1.65844),
        (-23.984, 4.05, None),
        (-17.421, 1.7, 1.8061),  # 25
        (-65.919, 0.1, None),
        (71.111, 3.5, 1.697),
        (-186.041, d28, None),  # 28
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
