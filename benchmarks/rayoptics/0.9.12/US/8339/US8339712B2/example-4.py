"""Zoom lens, 17 elements, 81.5 to 392 mm, f/4.7 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d21, d26, d29
    1: (1.0, 65.91, 7.37, 38.09, 26.83, 54.991804),
    2: (32.52, 26.19, 15.57, 29.93, 25.29, 64.704785),
    3: (51.64, 1.03, 21.61, 44.81, 1.61, 73.542737),
}


def rows(d5, d13, d18, d21, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (149.7243, 2.5, 1.79504),  # 1
        (87.6167, 10.0, 1.49782),
        (-766.3399, 0.2, None),
        (80.4609, 9.0, 1.49782),
        (1010.7373, d5, None),  # 5
        (171.2447, 2.8, 1.79952),
        (39.8614, 3.8, None),
        (51.817, 1.6, 1.6779),
        (39.465, 3.7, 1.79504),
        (67.3033, 4.7, None),  # 10
        (-69.4371, 1.9, 1.6968),
        (44.2653, 3.6, 1.7847),
        (222.7146, d13, None),
        (119.968, 3.1, 1.7725),
        (639.3796, 0.2, None),  # 15
        (58.2905, 5.6, 1.49782),
        (-128.545, 2.2, 1.80809),
        (-422.5145, d18, None),
        (-103.3774, 2.0, 1.48749),
        (2465.6583, 3.0, None),  # 20
        (0.0, d21, None),
        (209.8911, 4.0, 1.48749),
        (-75.5934, 0.1, None),
        (63.1794, 6.0, 1.48749),
        (-50.5413, 1.2, 1.834),  # 25
        (-240.6249, d26, None),
        (-103.5005, 3.5, 1.80518),
        (-37.232, 1.1, 1.795),
        (116.4975, d29, None),  # 29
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
