"""Zoom lens, 15 elements, 1 to 9.19 mm, f/1.45 to 1.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d29
    1: (0.1602, 4.4474, 0.4202, 1.073297),
    2: (3.1722, 1.0659, 0.7896, 1.074193),
    3: (4.2615, 0.4241, 0.3422, 1.076058),
}


def rows(d5, d10, d12, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (13.148, 0.313, 1.80518),  # 1
        (5.556, 1.096, 1.61272),
        (-24.095, 0.018, None),
        (4.868, 0.602, 1.62299),
        (15.485, d5, None),  # 5
        (11.836, 0.144, 1.834),
        (1.653, 0.546, None),
        (-2.032, 0.12, 1.6968),
        (2.304, 0.421, 1.84666),
        (-9.521, d10, None),  # 10
        (-2.427, 0.12, 1.6968),
        (-20.226, d12, None),
        (11.427, 0.469, 1.713),
        (-2.901, 0.156, None),
        (0.0, 0.241, None),  # 15
        (3.896, 0.385, 1.62299),
        (-44.828, 0.224, None),
        (-2.97, 0.144, 1.84666),
        (-9.801, 0.018, None),
        (2.348, 0.481, 1.63854),  # 20
        (7.946, 1.055, None),
        (2.425, 0.12, 1.80518),
        (1.398, 0.246, None),
        (7.955, 0.253, 1.51633),
        (-22.51, 0.018, None),  # 25
        (2.201, 0.385, 1.63854),
        (0.0, 0.602, None),
        (0.0, 0.722, 1.51633),
        (0.0, d29, None),  # 29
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
