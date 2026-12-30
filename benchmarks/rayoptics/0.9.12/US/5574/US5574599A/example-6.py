"""Zoom lens, 8 elements, 39 to 104.82 mm, f/4.1 to 8.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (22.09, 10.06, 23.180076),
    2: (11.69, 8.0, 35.899589),
    3: (0.84, 4.47, 71.396035),
}


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-103.674, 1.4, 1.7432),  # 1
        (20.567, 2.61, None),
        (24.451, 3.6, 1.69895),
        (103.654, d4, None),
        (42.474, 3.0, 1.51633),  # 5
        (-42.474, 0.3, None),
        (17.057, 3.85, 1.51633),
        (58.696, 0.85, None),
        (-62.761, 6.8, 1.84666),
        (19.768, 0.46, None),  # 10
        (33.572, 3.0, 1.69895),
        (-33.572, d12, None),
        (-57.073, 2.5, 1.60342),
        (-20.411, 4.28, None),
        (-16.114, 1.1, 1.60311),  # 15
        (376.813, d16, None),  # 16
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
