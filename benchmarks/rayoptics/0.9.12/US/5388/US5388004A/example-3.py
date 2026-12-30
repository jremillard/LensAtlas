"""Zoom lens, 13 elements, 4.63 to 55.07 mm, f/2.06 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d5, d10, d14, d16, d21, d23
    1: (0.6, 21.76, 1.4, 7.22, 5.77, 1.995721),
    2: (11.79, 10.57, 2.59, 3.45, 8.34, 2.00001),
    3: (19.36, 3.0, 5.5, 4.31, 4.57, 2.002485),
    4: (0.6, 21.76, 1.4, 7.2, 5.78, 2.0069),
    5: (11.79, 10.57, 2.59, 1.85, 8.71, 2.00709),
    6: (19.36, 3.0, 5.5, 1.5, 7.38, 2.00244),
}


def rows(d5, d10, d14, d16, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (59.966, 0.8, 1.80518),  # 1
        (25.375, 6.5, 1.58913),
        (-175.877, 0.2, None),
        (21.464, 4.1, 1.6968),
        (58.764, d5, None),  # 5
        (114.725, 0.65, 1.7725),
        (7.207, 3.7, None),
        (-19.62, 0.6, 1.7725),
        (9.559, 2.2, 1.84666),
        (65.699, d10, None),  # 10
        (61.422, 1.85, 1.62299),
        (-23.312, 0.2, None),
        (11.699, 2.5, 1.48749),
        (-54.075, d14, None),
        (-17.891, 0.65, 1.6968),  # 15
        (19.373, d16, None),
        (27.449, 2.3, 1.6968),
        (-25.503, 0.2, None),
        (12.698, 0.6, 1.84666),
        (6.275, 3.3, 1.58913),  # 20
        (359.96, d21, None),
        (0.0, 4.9, 1.51633),
        (0.0, d23, None),  # 23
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
