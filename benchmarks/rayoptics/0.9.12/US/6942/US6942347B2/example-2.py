"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (13.03, 7.11, 0.83, 5.97, 0.5),
    2: (5.92, 7.02, 1.12, 6.88, 6.48),
    3: (0.57, 7.35, 1.54, 6.73, 11.25),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (194.071, 4.44, 1.51633),  # 1
        (-105.327, 0.2, None),
        (129.897, 1.6, 1.48749),
        (29.079, 8.17, None),
        (-38.113, 1.35, 1.51633),  # 5
        (38.112, 8.84, None),
        (100.654, 2.77, 1.834),
        (-249.951, d8, None),
        (57.764, 4.84, 1.79952),
        (-49.11, 0.4, None),  # 10
        (-41.778, 1.1, 1.84666),
        (-109.085, d12, None),
        (35.219, 6.48, 1.6968),
        (-75.545, d14, None),
        (0.0, 3.04, None),  # 15
        (-62.942, 0.95, 1.51742),
        (21.172, d17, None),
        (-18.322, 1.2, 1.74077),
        (36.168, 5.7, 1.60311),
        (-23.922, 0.2, None),  # 20
        (-73.979, 2.55, 1.834),
        (-33.617, d22, None),
        (52.999, 3.68, 1.7859),
        (1634.404, 2.5, None),
        (0.0, 35.0, 1.51633),  # 25
        (0.0, 0.2, None),
        (73.458, 2.5, 1.834),
        (0.0, 5.834999, None),  # 28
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
