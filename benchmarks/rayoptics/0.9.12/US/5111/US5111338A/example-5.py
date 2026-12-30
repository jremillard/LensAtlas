"""Zoom lens, 13 elements, 28.8 to 194 mm, f/4.1 to 9.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21, d27
    1: (57.89, 2.06, 9.51, 7.024782),
    2: (11.7, 5.68, 1.52, 44.811758),
    3: (0.98, 2.39, 3.1, 96.705926),
}


def rows(d4, d15, d21, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-1588.68, 1.8, 1.7725),  # 1
        (29.62, 4.76, None),
        (31.37, 5.49, 1.68893),
        (55.84, d4, None),
        (41.15, 3.46, 1.48749),  # 5
        (-422.32, 0.09, None),
        (22.09, 5.07, 1.51633),
        (81.17, 0.09, None),
        (22.71, 3.57, 1.51633),
        (53.49, 3.39, None),  # 10
        (0.0, 1.94, None),
        (-171.87, 1.39, 2.02244),
        (17.97, 0.91, None),
        (24.83, 2.98, 1.56732),
        (-123.12, d15, None),  # 15
        (153.86, 2.24, 1.51742),
        (-42.13, 0.11, None),
        (-60.28, 0.78, 1.7859),
        (86.88, 0.44, None),
        (97.24, 1.77, 1.56732),  # 20
        (-221.8, d21, None),
        (40.51, 5.66, 1.68893),
        (-35.72, 0.99, None),
        (-26.42, 1.34, 1.71299),
        (-193.52, 3.77, None),  # 25
        (-23.84, 1.67, 1.6968),
        (-400.66, d27, None),  # 27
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
