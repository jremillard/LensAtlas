"""Zoom lens, 11 elements, 82.8 to 192.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8, d11, d17, d20
    1: (1.59, 22.35, 0.45, 18.93, 39.979938),
    2: (27.45, 11.48, 11.32, 10.37, 48.52136),
    3: (42.0, 4.73, 18.07, 1.28, 57.599709),
}


def rows(d4, d8, d11, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (52.29, 1.8, 1.80518),  # 1
        (37.34, 0.45, None),
        (39.64, 5.0, 1.6516),
        (-4800.15, d4, None),
        (-54.84, 1.2, 1.801),  # 5
        (23.5, 1.0, None),
        (25.39, 3.0, 1.84666),
        (539.21, d8, None),
        (-125.69, 1.2, 1.84666),
        (81.08, 4.5, 1.51118),  # 10
        (-27.8, d11, None),
        (35.2, 3.2, 1.54814),
        (-85.53, 1.4, None),
        (-30.47, 1.2, 1.84666),
        (-51.49, 0.15, None),  # 15
        (-85.72, 2.5, 1.51118),
        (-35.59, d17, None),
        (-95.81, 2.5, 1.80518),
        (-26.29, 1.2, 1.7725),
        (37.15, d20, None),  # 20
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
