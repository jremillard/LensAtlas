"""Projection zoom lens, 24 to 31 mm, f/1.8, comparative example. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d10, d16, d25, d30
    1: (4.293, 9.56, 2.213, 1.31, 12.093),
    2: (2.859, 0.4289, 7.3351, 7.4278, 11.583),
}


def rows(d8, d10, d16, d25, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (73.987, 6.5, 1.8042),  # 1
        (332.503, 0.2, None),
        (38.76, 1.6, 1.7725),
        (23.517, 7.0, None),
        (216.726, 1.5, 1.60311),  # 5
        (27.66, 7.7, None),
        (-37.071, 1.4, 1.497),
        (55.411, d8, None),
        (103.9, 5.0, 1.835),
        (-85.168, d10, None),  # 10
        (48.456, 8.4, 1.64769),
        (-30.313, 1.0, 1.80518),
        (-73.216, 18.4, None),
        (45.117, 5.0, 1.4565),
        (-28.989, 1.0, 1.58913),  # 15
        (-41.277, d16, None),
        (-152.991, 2.2, 1.71736),
        (37.555, 5.5, None),
        (-17.294, 1.0, 1.7552),
        (52.037, 9.1, 1.60311),  # 20
        (-24.466, 0.2, None),
        (-4576.813, 5.5, 1.7725),
        (-60.737, 0.2, None),
        (66.106, 5.7, 1.60311),
        (1371.728, d25, None),  # 25
        (60.992, 6.1, 1.78472),
        (-615.667, 0.8, None),
        (0.0, 25.0, 1.58913),
        (0.0, 3.0, 1.5168),
        (0.0, d30, None),  # 30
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
print(json.dumps(out))
