"""Zoom lens, 10 elements, 36.22 to 130.5 mm, f/3.6 to 8.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (25.22, 8.74, 10.127308),
    2: (11.5, 1.82, 38.631366),
    3: (0.89, 0.42, 72.350459),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-67.29, 1.75, 1.744),  # 1
        (25.51, 1.19, None),
        (26.35, 5.19, 1.58347),
        (-379.76, d4, None),
        (58.08, 2.37, 1.51633),  # 5
        (-127.87, 0.19, None),
        (29.44, 5.89, 1.57099),
        (-22.67, 2.24, 1.84666),
        (-169.15, 2.11, None),
        (0.0, 6.28, None),  # 10
        (69.7, 1.33, 1.834),
        (25.11, 0.6, None),
        (44.09, 2.66, 1.69895),
        (-40.91, d14, None),
        (219.21, 2.8, 1.62004),  # 15
        (-35.98, 4.8, None),
        (-29.52, 1.3, 1.834),
        (76.46, 4.64, None),
        (-20.44, 1.5, 1.62299),
        (-42.52, d20, None),  # 20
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
