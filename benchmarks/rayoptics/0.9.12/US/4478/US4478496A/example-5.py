"""Tele zoom with fixed rear part, 103 to 195.3 mm, F/4.5, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d9, d21
    1: (1.47, 14.87, 53.729495),
    2: (32.53, 7.81, 53.746178),
    3: (46.23, 1.91, 53.742166),
}


def rows(d4, d9, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (87.91, 2.2, 1.80518),  # 1
        (54.23, 1.3, None),
        (56.62, 7.5, 1.60738),
        (-305.76, d4, None),
        (-1042.38, 1.6, 1.54771),  # 5
        (56.52, 3.63, None),
        (-52.77, 1.6, 1.67),
        (36.2, 3.7, 1.84666),
        (105.44, d9, None),
        (170.73, 5.0, 1.713),  # 10
        (-59.07, 0.77, None),
        (-85.88, 1.9, 1.7552),
        (-137.92, 0.15, None),
        (56.1, 6.7, 1.58267),
        (-45.28, 1.8, 1.84666),  # 15
        (-329.48, 12.2, None),
        (0.0, 44.39, None),
        (148.25, 3.8, 1.61117),
        (-102.26, 14.64, None),
        (-39.12, 2.5, 1.60729),  # 20
        (-160.99, d21, None),  # 21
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
