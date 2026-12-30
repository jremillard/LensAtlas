"""Zoom lens, 13 elements, 5.15 to 14.55 mm, f/1.6 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.26  # no value depends on it

POSITIONS = {  # d6, d9, d14, d18, d23, d25
    1: (13.51, 14.87, 2.7, 13.01, 2.0, 10.52701),
    2: (17.36, 2.49, 10.03, 6.73, 9.48, 10.52719),
    3: (11.84, 2.32, 14.92, 2.54, 14.47, 10.53324),
}


def rows(d6, d9, d14, d18, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (75.43, 4.0, 1.834),  # 1
        (289.18, 0.15, None),
        (25.71, 1.7, 1.7725),
        (13.04, 6.86, None),
        (45.22, 1.5, 1.7725),  # 5
        (17.66, d6, None),
        (-22.78, 0.8, 1.7725),
        (14.99, 2.5, 1.84666),
        (125.78, d9, None),
        (61.26, 0.8, 1.84666),  # 10
        (14.0, 4.2, 1.53172),
        (-39.38, 0.15, None),
        (22.13, 3.5, 1.6968),
        (-44.02, d14, None),
        (0.0, 2.2, None),  # 15
        (-35.35, 0.8, 1.7725),
        (10.95, 2.8, 1.76182),
        (30.17, d18, None),
        (34.11, 3.4, 1.6968),
        (-27.34, 0.15, None),  # 20
        (21.96, 5.2, 1.60311),
        (-15.61, 0.8, 1.84666),
        (-286.33, d23, None),
        (0.0, 6.0, 1.51633),
        (0.0, d25, None),  # 25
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
