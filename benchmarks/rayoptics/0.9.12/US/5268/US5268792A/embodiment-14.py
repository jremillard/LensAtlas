"""Compact zoom lens for 35 mm film, f = 36.2 to 53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d8, d12
    1: (7.228, 1.558, 15.366, 4.1),
    2: (1.913, 1.558, 13.534, 16.614),
    3: (4.362, 1.558, 14.109, 10.378),
}


def rows(d2, d4, d8, d12):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-32.554, 1.3, 1.59142),  # 1
        (55.013, d2, None),
        (113.511, 2.7, 1.77621),
        (-31.761, d4, None),
        (12.136, 3.7, 1.48914),  # 5
        (-29.225, 1.0, 1.65222),
        (38.755, 3.348, None),
        (0.0, d8, None),
        (-8.541, 1.2, 1.71615),
        (-14.147, 0.2, None),  # 10
        (310.334, 4.4, 1.57829),
        (-48.348, d12, None),
        (0.0, 6.909, None),  # 13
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
