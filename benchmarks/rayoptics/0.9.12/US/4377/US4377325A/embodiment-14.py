"""Zoom lens, 9 elements, 102.43 to 193 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d6, d9, d15
    1: (6.883, 41.409, 3.978, 105.199487),
    2: (27.205, 21.087, 24.3, 105.109184),
    3: (41.8, 6.492, 38.895, 104.978052),
}


def rows(d3, d6, d9, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (112.359, 8.12, 1.6935),  # 1
        (-112.0, 2.54, 1.68893),
        (452.529, d3, None),
        (-93.072, 2.01, 1.72),
        (30.606, 5.29, 1.80518),  # 5
        (89.243, d6, None),
        (62.002, 1.46, 1.7847),
        (35.748, 8.67, 1.51112),
        (-73.57, d9, None),
        (58.62, 4.29, 1.741),  # 10
        (-450.663, 6.98, None),
        (-52.901, 1.79, 1.57501),
        (55.615, 6.1, None),
        (-41.768, 5.36, 1.757),
        (-32.06, d15, None),  # 15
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
