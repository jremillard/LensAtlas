"""Zoom lens, 16 elements, 8 to 64 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.4  # no value depends on it

POSITIONS = {  # d5, d10, d12, d31
    1: (1.0004, 26.9879, 4.353, 19.99462),
    2: (18.066, 7.779, 6.499, 19.99226),
    3: (27.31, 3.319, 1.716, 19.98341),
}


def rows(d5, d10, d12, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (84.5007, 1.87, 1.78472),  # 1
        (38.6265, 13.8, 1.62299),
        (-359.3933, 0.15, None),
        (37.8232, 8.2, 1.62041),
        (153.8556, d5, None),  # 5
        (297.3091, 0.9, 1.7725),
        (13.1817, 5.0, None),
        (-24.5364, 1.0, 1.72916),
        (12.5119, 4.1, 1.80518),
        (-382.8361, d10, None),  # 10
        (-17.4706, 1.0, 1.6968),
        (-83.2942, d12, None),
        (-58.7565, 3.5, 1.6223),
        (-23.1305, 0.15, None),
        (83.8158, 3.5, 1.51742),  # 15
        (-49.0445, 5.0, None),
        (0.0, 1.4, None),
        (82.7336, 3.6, 1.51633),
        (-63.131, 0.15, None),
        (40.0872, 3.3989, 1.51633),  # 20
        (-252.9334, 2.2493, None),
        (-26.3481, 1.1206, 1.84666),
        (-134.8965, 8.6193, None),
        (49.2015, 1.6583, 1.84666),
        (26.8478, 2.501, None),  # 25
        (-322.1967, 2.4268, 1.48749),
        (-42.3196, 0.1513, None),
        (102.1009, 4.2325, 1.51633),
        (-23.0642, 0.1543, None),
        (22.8337, 2.9968, 1.48749),  # 30
        (73.1952, d31, None),  # 31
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
