"""Zoom lens, 10 elements, 100 to 195 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d20
    1: (68.39, 88.276766),
    2: (21.77, 116.91546),
    3: (0.25, 142.686337),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (247.982, 3.61, 1.834),  # 1
        (56.899, 10.72, None),
        (-4553.575, 2.93, 1.804),
        (264.703, 3.7, None),
        (82.2, 6.44, 1.80518),  # 5
        (302.284, d6, None),
        (67.126, 5.37, 1.64),
        (255.744, 0.12, None),
        (54.277, 4.88, 1.72916),
        (120.758, 0.12, None),  # 10
        (44.629, 4.39, 1.51821),
        (75.505, 6.73, None),
        (238.778, 8.98, 1.80518),
        (30.186, 12.67, None),
        (63.005, 9.91, 1.6223),  # 15
        (-130.347, 1.64, None),
        (94.915, 4.31, 1.5927),
        (-55.2, 1.47, None),
        (-52.075, 1.9, 1.804),
        (82.384, d20, None),  # 20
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
