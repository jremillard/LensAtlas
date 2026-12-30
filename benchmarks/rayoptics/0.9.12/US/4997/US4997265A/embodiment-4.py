"""Reproduction lens, 6 elements, 88.8 mm, f/7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6, d7, d9, d11, d13
    1: (1.434, 0.472, 2.029, 2.054, 0.55, 1.715, 257.4025),
    2: (0.14, 0.752, 3.235, 3.235, 0.752, 0.14, 191.2014),
    3: (1.715, 0.55, 2.054, 2.029, 0.472, 1.434, 125.0001),
}


def rows(d2, d4, d6, d7, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-27.199, 3.57, 1.834),  # 1
        (-66.222, d2, None),
        (-3061.571, 5.122, 1.7432),
        (-22.497, d4, None),
        (-20.82, 1.86, 1.56732),  # 5
        (-41.251, d6, None),
        (0.0, d7, None),
        (41.241, 1.86, 1.56732),
        (20.82, d9, None),
        (22.497, 5.122, 1.7432),  # 10
        (3061.571, d11, None),
        (66.222, 3.57, 1.834),
        (27.199, d13, None),  # 13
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
