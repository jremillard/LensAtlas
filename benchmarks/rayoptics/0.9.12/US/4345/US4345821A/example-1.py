"""Zoom lens, 18 elements, 186 to 390 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d20, d32
    1: (1.85, 76.02, 8.39, 46.875627),
    2: (34.37, 37.98, 13.91, 46.997307),
    3: (67.16, 1.94, 17.17, 46.855885),
}


def rows(d7, d12, d20, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (216.203, 11.0, 1.48749),  # 1
        (-368.288, 0.1, None),
        (210.0, 11.55, 1.48749),
        (-300.0, 1.05, None),
        (-289.67, 8.22, 1.7725),  # 5
        (159.718, 9.5, 1.48749),
        (0.0, d7, None),
        (2539.34, 6.5, 1.618),
        (140.152, 9.24, None),
        (-102.0, 9.76, 1.80518),  # 10
        (-62.234, 2.89, 1.618),
        (636.576, d12, None),
        (400.0, 7.09, 1.618),
        (-117.0, 0.1, None),
        (89.24, 11.82, 1.64328),  # 15
        (-89.24, 2.99, 1.74077),
        (-2221.231, 0.1, None),
        (54.0, 8.25, 1.618),
        (921.767, 2.68, 1.68893),
        (48.8, d20, None),  # 20
        (-155.0, 2.49, 1.816),
        (89.373, 0.1, None),
        (39.688, 6.06, 1.61293),
        (199.61, 16.27, None),
        (189.738, 2.22, 1.83481),  # 25
        (29.702, 1.26, None),
        (34.227, 4.27, 1.6727),
        (328.301, 71.17, None),
        (-46.966, 3.4, 1.83481),
        (-85.0, 2.38, None),  # 30
        (75.123, 4.5, 1.61293),
        (317.405, d32, None),  # 32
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
