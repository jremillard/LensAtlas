"""Zoom lens, 14 elements, 14.001 to 66.506 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.7  # no value depends on it

POSITIONS = {  # d5, d10, d14, d28
    1: (1.187, 22.277, 7.295, 13.019),
    2: (14.8922, 16.224, -0.3572, 13.019),
    3: (21.8441, 1.6398, 7.2751, 13.019),
}


def rows(d5, d10, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (95.272, 1.4, 1.80518),  # 1
        (39.047, 7.32, 1.58913),
        (-114.42, 0.15, None),
        (30.544, 4.58, 1.58913),
        (106.731, d5, None),  # 5
        (149.915, 0.9, 1.58913),
        (12.095, 2.86, None),
        (-17.698, 0.9, 1.6935),
        (14.436, 2.87, 1.80518),
        (288.052, d10, None),  # 10
        (52.498, 1.0, 1.64769),
        (18.896, 0.47, None),
        (20.251, 3.61, 1.53996),
        (-32.43, d14, None),
        (0.0, 7.5, 1.51633),  # 15
        (0.0, 2.0, None),
        (0.0, 1.68, None),
        (21.818, 3.45, 1.62041),
        (116.33, 7.37, None),
        (0.0, 4.25, None),  # 20
        (-86.174, 4.2, 1.80518),
        (15.402, 3.88, None),
        (30.872, 4.03, 1.60311),
        (-34.423, 0.5, None),
        (26.715, 4.88, 1.57135),  # 25
        (-46.357, 2.0, None),
        (0.0, 6.0, 1.51633),
        (0.0, d28, None),  # 28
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
