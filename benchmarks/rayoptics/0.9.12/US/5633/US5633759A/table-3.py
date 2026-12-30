"""Zoom lens, 13 elements, 102.5 to 390.3 mm, f/4.6 to 6.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d19, d24
    1: (4.0, 58.602, 30.41, 37.276542),
    2: (43.258, 30.789, 18.966, 66.49666),
    3: (88.212, 3.801, 0.999, 102.376893),
}


def rows(d5, d9, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (142.71, 3.296, 1.7495),  # 1
        (84.932, 8.3, 1.4931),
        (-494.257, 0.2, None),
        (102.571, 4.7, 1.4931),
        (355.074, d5, None),  # 5
        (-97.704, 1.4, 1.713),
        (60.846, 5.167, None),
        (79.186, 2.0, 1.7552),
        (-1716.767, d9, None),
        (878.472, 2.41, 1.5168),  # 10
        (-109.926, 1.536, None),
        (-148.68, 1.48, 1.80741),
        (59.466, 2.785, None),
        (145.246, 2.589, 1.48749),
        (-96.642, 0.1, None),  # 15
        (82.48, 2.901, 1.48749),
        (-132.272, 0.1, None),
        (51.542, 3.75, 1.48749),
        (-104.191, d19, None),
        (76.034, 1.4, 1.7545),  # 20
        (30.217, 3.599, None),
        (-108.973, 4.09, 1.67339),
        (-22.122, 1.5, 1.713),
        (480.277, d24, None),  # 24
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
