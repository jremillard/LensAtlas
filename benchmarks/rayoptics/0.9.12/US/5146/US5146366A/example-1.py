"""Zoom lens, 13 elements, 1 to 5.7 mm, f/2 to 2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d12, d27
    1: (0.16, 2.03, 0.18, 0.707781),
    2: (1.32, 0.63, 0.42, 0.71962),
    3: (1.94, 0.29, 0.14, 0.716101),
}


def rows(d5, d10, d12, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (12.783, 0.139, 1.80518),  # 1
        (3.398, 0.597, 1.62299),
        (-8.323, 0.027, None),
        (2.444, 0.375, 1.6968),
        (6.501, d5, None),  # 5
        (5.728, 0.111, 1.7725),
        (1.05, 0.271, None),
        (-1.301, 0.097, 1.7725),
        (1.302, 0.291, 1.80518),
        (-7.266, d10, None),  # 10
        (-2.342, 0.111, 1.6968),
        (-182.651, d12, None),
        (5.105, 0.319, 1.6968),
        (-2.243, 0.458, None),
        (0.0, 0.305, None),  # 15
        (3.732, 0.319, 1.51742),
        (-7.501, 0.187, None),
        (-1.324, 0.111, 1.80518),
        (-2.072, 0.02, None),
        (1.592, 0.403, 1.58913),  # 20
        (-14.002, 0.404, None),
        (3.594, 0.111, 1.80518),
        (1.043, 0.101, None),
        (2.245, 0.347, 1.56732),
        (-2.247, 0.75, None),  # 25
        (0.0, 0.639, 1.51633),
        (0.0, d27, None),  # 27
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
