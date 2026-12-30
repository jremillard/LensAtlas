"""Zoom lens, 14 elements, 61.5 to 175.5 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d24, d28
    1: (4.091, 34.895, 5.43, 54.388876),
    2: (28.48, 20.671, 8.158, 54.38588),
    3: (38.591, 0.654, 18.064, 54.373624),
}


def rows(d6, d14, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (106.48, 2.5, 1.80518),  # 1
        (65.71, 1.2, None),
        (59.88, 7.5, 1.47069),
        (-483.33, 0.15, None),
        (61.68, 5.2, 1.51633),  # 5
        (118.86, d6, None),
        (-1825.47, 3.8, 1.617),
        (-70.26, 0.12, None),
        (255.67, 1.48, 1.7725),
        (35.46, 5.2, None),  # 10
        (-26.29, 1.48, 1.7859),
        (49.78, 1.4, None),
        (61.75, 4.6, 1.80518),
        (-72.01, d14, None),
        (146.01, 3.5, 1.48749),  # 15
        (-93.72, 0.12, None),
        (53.04, 4.4, 1.48749),
        (-2191.73, 0.12, None),
        (23.72, 5.45, 1.48749),
        (52.78, 5.2, None),  # 20
        (127.72, 1.8, 1.80518),
        (23.39, 2.2, None),
        (51.19, 4.5, 1.64769),
        (-79.16, d24, None),
        (210.61, 4.0, 1.65128),  # 25
        (257.53, 4.5, None),
        (-35.09, 2.0, 1.7859),
        (-56.42, d28, None),  # 28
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
