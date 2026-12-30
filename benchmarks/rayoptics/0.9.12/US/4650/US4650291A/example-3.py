"""Zoom lens, 12 elements, 83.8 to 197.3 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d8, d20
    1: (0.84, 17.57, 61.729504),
    2: (42.49, 10.91, 61.744098),
    3: (56.92, 5.48, 61.742281),
}


def rows(d3, d8, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (86.86, 2.6, 1.80518),  # 1
        (45.0, 9.3, 1.6393),
        (-363.58, d3, None),
        (-1712.75, 1.45, 1.7725),
        (60.48, 2.35, None),  # 5
        (-49.1, 2.5, 1.7725),
        (26.12, 4.1, 1.84666),
        (127.76, d8, None),
        (349.71, 2.6, 1.7725),
        (-60.76, 0.15, None),  # 10
        (52.73, 4.8, 1.735),
        (-37.7, 1.5, 1.84666),
        (1223.59, 1.6, None),
        (0.0, 26.68, None),
        (75.22, 2.99, 1.68893),  # 15
        (276.89, 2.18, 1.48749),
        (32.11, 24.87, None),
        (106.47, 5.8, 1.55671),
        (-50.39, 2.01, 1.8061),
        (-141.54, d20, None),  # 20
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
