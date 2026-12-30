"""Zoom lens, 14 elements, 1 to 5.955 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d28
    1: (0.094, 3.006, 0.404, 0.034659),
    2: (2.048, 0.768, 0.688, 0.034751),
    3: (2.882, 0.26, 0.362, 0.035887),
}


def rows(d5, d10, d12, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (9.042, 0.235, 1.80518),  # 1
        (4.214, 0.883, 1.51633),
        (-14.611, 0.013, None),
        (4.0, 0.541, 1.60311),
        (25.091, d5, None),  # 5
        (18.522, 0.106, 1.7725),
        (1.623, 0.387, None),
        (-2.015, 0.097, 1.6968),
        (2.015, 0.284, 1.84666),
        (-37.471, d10, None),  # 10
        (-2.345, 0.097, 1.6968),
        (-19.479, d12, None),
        (10.951, 0.461, 1.6968),
        (-2.181, 0.097, None),
        (2.547, 0.355, 1.56384),  # 15
        (-93.173, 0.258, None),
        (-2.212, 0.111, 1.84666),
        (-8.289, 0.013, None),
        (1.803, 0.488, 1.60311),
        (-12.252, 0.882, None),  # 20
        (-5.284, 0.071, 1.834),
        (1.216, 0.255, None),
        (11.581, 0.266, 1.51633),
        (-1.688, 0.013, None),
        (1.387, 0.408, 1.51633),  # 25
        (-8.544, 0.799, None),
        (0.0, 0.532, 1.51633),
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
