"""Zoom lens for a 35 mm camera, 10 elements, 35.88 to 102.78 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d19
    1: (0.872, 33.806, 3.487, 45.5196),
    2: (12.183, 21.626, 13.104, 45.4789),
    3: (38.986, 1.492, 37.472, 45.5515),
}


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (126.272, 1.5, 1.80518),  # 1
        (66.445, 5.558, 1.816),
        (84033.6, d3, None),
        (187.195, 1.2, 1.863),
        (20.714, 6.4, None),  # 5
        (-70.881, 1.4, 1.618),
        (173.471, 0.1, None),
        (36.076, 3.8, 1.76182),
        (4990.87, d9, None),
        (33.59, 3.738, 1.757),  # 10
        (327.361, 4.361, None),
        (24.128, 3.738, 1.6968),
        (64.83, 1.869, None),
        (-147.772, 3.738, 1.84666),
        (21.629, 2.492, None),  # 15
        (104.115, 3.115, 1.62588),
        (-36.988, d17, None),
        (63.882, 3.115, 1.62588),
        (114.951, d19, None),  # 19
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
