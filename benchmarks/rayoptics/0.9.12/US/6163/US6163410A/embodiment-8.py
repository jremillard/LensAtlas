"""Zoom lens, 7 elements, 6.55 to 19.46 mm, f/3.6 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.33  # no value depends on it

POSITIONS = {  # d4, d11, d13
    1: (11.53674, 2.09559, 2.60453),
    2: (5.9688, 2.70333, 7.5784),
    3: (0.5, 7.71887, 8.04678),
}


def rows(d4, d11, d13):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (40.908, 0.7999, 1.6968),  # 1
        (5.7662, 1.4033, None),
        (6.1102, 1.2293, 1.84666),
        (7.3191, d4, None),
        (0.0, 0.5, None),  # 5
        (10.7147, 1.2317, 1.7725),
        (-202.6535, 2.72, None),
        (15.4248, 1.6245, 1.883),
        (-7.0963, 0.1988, None),
        (-6.0819, 0.8, 1.84666),  # 10
        (59.2972, d11, None),
        (15.5725, 0.8, 1.54814),
        (5.7769, d13, None),
        (13.2623, 1.9556, 1.883),
        (-40.0039, 0.1998, None),  # 15
        (0.0, 1.6, 1.51633),
        (0.0, 1.6, 1.51633),
        (0.0, 0.4, None),
        (0.0, 0.75, 1.51633),
        (0.0, 1.1663, None),  # 20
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
