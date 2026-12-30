"""Zoom lens, 11 elements, 106.83 to 203.88 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d21
    1: (3.02, 38.92, 197.72249),
    2: (13.92, 23.38, 202.062974),
    3: (20.04, 4.31, 214.875085),
}


def rows(d5, d11, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (167.16, 2.8, 1.80518),  # 1
        (77.73, 8.4, 1.51633),
        (-196.87, 0.2, None),
        (59.58, 6.0, 1.51633),
        (325.07, d5, None),  # 5
        (238.1, 1.8, 1.6968),
        (34.72, 7.39, None),
        (-49.15, 1.7, 1.71299),
        (84.48, 2.11, None),
        (81.21, 5.25, 1.84666),  # 10
        (-226.79, d11, None),
        (0.0, 1.0, None),
        (655.8, 7.0, 1.51742),
        (-50.87, 1.35, None),
        (-40.13, 2.1, 1.7725),  # 15
        (-62.86, 31.11, None),
        (-192.16, 3.0, 1.80518),
        (192.16, 11.85, 1.51633),
        (-59.83, 0.2, None),
        (1636.82, 6.3, 1.51633),  # 20
        (-126.64, d21, None),  # 21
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
