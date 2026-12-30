"""Zoom lens for a copying machine, 6 elements, 322.61 to 342.13 mm, f/11.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d6, d7, d9, d13
    1: (6.402, 4.843, 4.843, 6.402, 755.7759),
    2: (5.19, 6.055, 6.055, 5.19, 638.4434),
    3: (5.568, 5.677, 5.677, 5.568, 572.418),
    4: (7.582, 3.663, 3.663, 7.582, 475.3557),
}


def rows(d4, d6, d7, d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (99.693, 19.44, 1.65844),  # 1
        (139.426, 9.871, None),
        (-147.267, 4.366, 1.61659),
        (185.729, d4, None),
        (-7207.246, 7.563, 1.744),  # 5
        (-114.174, d6, None),
        (0.0, d7, None),
        (114.174, 7.563, 1.744),
        (7207.246, d9, None),
        (-185.729, 4.366, 1.61659),  # 10
        (147.267, 9.871, None),
        (-139.426, 19.44, 1.65844),
        (-99.693, d13, None),  # 13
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
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
print(json.dumps(out))
