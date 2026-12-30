"""Zoom lens, 15 elements, 36.235 to 101.295 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d14, d28
    1: (0.764, 7.673, 10.418, 43.33117),
    2: (9.901, 2.376, 7.184, 51.85278),
    3: (17.377, 0.548, 0.293, 60.5765),
}


def rows(d5, d13, d14, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (136.988, 2.5, 1.80518),  # 1
        (53.184, 9.0, 1.51633),
        (-104.043, 0.1, None),
        (30.479, 4.8, 1.6516),
        (56.486, d5, None),  # 5
        (52.644, 1.5, 1.7725),
        (16.297, 3.2, None),
        (152.848, 3.0, 1.72825),
        (-40.125, 1.0, 1.72),
        (76.052, 2.8, None),  # 10
        (-17.423, 1.0, 1.66671),
        (27.345, 3.2, 1.834),
        (-55.989, d13, None),
        (0.0, d14, None),
        (31.182, 5.14, 1.48749),  # 15
        (-80.213, 2.0, None),
        (957.849, 3.3, 1.48749),
        (-61.412, 0.11, None),
        (100.245, 3.0, 1.617),
        (-131.354, 4.25, None),  # 20
        (-22.878, 2.0, 1.84666),
        (-35.645, 0.2, None),
        (68.089, 8.05, 1.80518),
        (30.546, 3.47, None),
        (15585.232, 4.0, 1.61921),  # 25
        (-45.091, 0.11, None),
        (51.892, 5.08, 1.5596),
        (133.727, d28, None),  # 28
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
out["f_g1"] = None  # this program cannot calculate it
out["f_g2"] = None  # this program cannot calculate it
out["f_g3"] = None  # this program cannot calculate it
print(json.dumps(out))
