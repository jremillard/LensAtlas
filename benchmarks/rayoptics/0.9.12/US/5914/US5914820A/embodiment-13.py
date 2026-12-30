"""Zoom lens, 12 elements, 82.5 to 55 mm, f/2.97 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d25
    1: (3.0, 23.041, 13.37743),
    2: (15.766, 9.969, 13.377527),
    3: (26.707, 2.5, 13.37769),
}


def rows(d6, d11, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (862.232, 4.0, 1.62041),  # 1
        (44.14, 10.0, None),
        (-162.503, 3.0, 1.62041),
        (195.625, 0.5, None),
        (88.362, 5.0, 1.84666),  # 5
        (418.176, d6, None),
        (107.383, 5.0, 1.618),
        (-111.942, 0.5, None),
        (70.519, 3.0, 1.84666),
        (37.867, 7.0, 1.618),  # 10
        (-420.978, d11, None),
        (35.819, 6.0, 1.80518),
        (59.423, 3.0, None),
        (188.974, 3.0, 1.74),
        (36.572, 8.0, None),  # 15
        (536.386, 4.0, 1.84666),
        (53.063, 20.5, None),
        (-1063.366, 6.0, 1.62041),
        (-78.508, 0.1, None),
        (-724.743, 7.5, 1.62041),  # 20
        (-97.491, 0.1, None),
        (61.183, 8.0, 1.5168),
        (263.94, 5.0, None),
        (0.0, 40.0, 1.5168),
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
