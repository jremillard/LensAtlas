"""Zoom lens, 8 elements, 36 to 68.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d15
    1: (32.39, 44.049295),
    2: (12.235, 54.413578),
    3: (0.607, 65.826282),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (40.707, 2.2, 1.79668),  # 1
        (22.266, 8.6, None),
        (-148.707, 1.4, 1.79631),
        (48.256, 2.119, None),
        (38.995, 4.7, 1.79504),  # 5
        (673.048, d6, None),
        (37.932, 3.2, 1.78797),
        (645.844, 0.1, None),
        (26.345, 7.086, 1.713),
        (-130.0, 1.5, 1.86074),  # 10
        (64.526, 3.807, None),
        (-128.042, 2.605, 1.80368),
        (20.023, 3.005, None),
        (50.958, 3.2, 1.66755),
        (-35.962, d15, None),  # 15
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
