"""Zoom lens, 12 elements, 76 to 201 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d21
    1: (1.73, 37.58, 12.09, 39.02088),
    2: (26.25, 23.15, 2.0, 39.01811),
    3: (39.92, 1.48, 10.0, 39.06832),
}


def rows(d5, d10, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (100.12, 3.0, 1.785),  # 1
        (58.56, 7.34, 1.51),
        (0.0, 0.3, None),
        (97.87, 5.15, 1.51),
        (-539.86, d5, None),  # 5
        (-205.76, 1.5, 1.72),
        (70.027, 3.74, None),
        (-84.552, 1.5, 1.72),
        (27.698, 4.51, 1.785),
        (126.25, d10, None),  # 10
        (104.624, 6.08, 1.487),
        (-32.924, 1.2, 1.785),
        (-51.566, d13, None),
        (32.652, 6.24, 1.573),
        (-85.34, 2.0, 1.806),  # 15
        (175.96, 4.81, None),
        (0.0, 42.66, None),
        (-19.451, 2.0, 1.804),
        (-37.265, 0.3, None),
        (101.789, 2.27, 1.673),  # 20
        (-300.14, d21, None),  # 21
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
