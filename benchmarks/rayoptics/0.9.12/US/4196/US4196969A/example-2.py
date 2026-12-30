"""Zoom lens, 12 elements, 100 to 195 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d18, d24
    1: (60.41, 11.73, 83.58072),
    2: (20.3, 6.3, 122.7239),
    3: (1.02, 3.7, 155.3176),
}


def rows(d6, d18, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (224.091, 3.61, 1.834),  # 1
        (52.831, 11.96, None),
        (-631.977, 2.93, 1.72916),
        (630.769, 3.05, None),
        (77.073, 6.44, 1.80518),  # 5
        (208.593, d6, None),
        (85.176, 6.15, 1.64),
        (528.837, 0.12, None),
        (59.403, 5.46, 1.6968),
        (120.931, 0.12, None),  # 10
        (42.802, 5.07, 1.51633),
        (65.623, 10.07, None),
        (192.384, 2.44, 1.80518),
        (35.021, 7.51, None),
        (247.823, 3.9, 1.51821),  # 15
        (-126.779, 0.12, None),
        (64.027, 3.9, 1.51821),
        (377.138, d18, None),
        (2820.048, 3.71, 1.5927),
        (-71.466, 2.43, None),  # 20
        (-82.822, 1.95, 1.64),
        (35.594, 1.17, None),
        (39.03, 3.71, 1.72916),
        (105.609, d24, None),  # 24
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
