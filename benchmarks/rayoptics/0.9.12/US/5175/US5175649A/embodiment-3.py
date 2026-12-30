"""Zoom lens, 7 elements, 10 to 20 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.5  # no value depends on it

POSITIONS = {  # d6, d14, d16
    1: (18.481, 7.884, 1.166794),
    2: (8.493, 10.521, 1.165484),
    3: (1.0, 14.479, 1.158908),
}


def rows(d6, d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (32.0139, 1.0, 1.7725),  # 1
        (10.2867, 3.0936, None),
        (-22.2287, 1.0, 1.7725),
        (-44.9979, 0.2528, None),
        (18.6731, 1.9, 1.80518),  # 5
        (37.4493, d6, None),
        (0.0, 0.2, None),
        (31.182, 1.9, 1.757),
        (-28.8371, 0.2, None),
        (7.8033, 3.408, 1.57309),  # 10
        (-21.0177, 3.7286, 1.80518),
        (6.0963, 4.2461, None),
        (18.57, 1.9, 1.7725),
        (-32.8903, d14, None),
        (0.0, 0.6, 1.51633),  # 15
        (0.0, d16, None),  # 16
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
