"""Symmetrical zoom lens for copying, 12 elements, magnification 0.264 to 3.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d19, d25
    1: (453.0266, 16.13, 16.13, 97.17095),
    2: (425.1676, 10.589, 10.589, 136.0886),
    3: (288.0147, 3.242, 3.242, 287.9514),
}


def rows(d6, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (43.18161, 1.99514, 1.6236),  # 1
        (70.30859, 5.45201, None),
        (-55.64474, 0.946, 1.55957),
        (33.95923, 1.23186, None),
        (36.53544, 3.45097, 1.53269),  # 5
        (167.11292, d6, None),
        (-538.71386, 2.46077, 1.69346),
        (-46.78787, 0.02358, None),
        (-895.93699, 0.72497, 1.66691),
        (52.6886, 0.85464, None),  # 10
        (60.71876, 1.71222, 1.66986),
        (0.0, 1.89119, None),
        (0.0, 1.89119, None),
        (0.0, 1.71222, 1.66986),
        (-60.71876, 0.85464, None),  # 15
        (-52.6886, 0.72497, 1.66691),
        (895.93699, 0.02358, None),
        (46.78787, 2.46077, 1.69346),
        (538.71386, d19, None),
        (-167.11292, 3.45097, 1.53269),  # 20
        (-36.53544, 1.23186, None),
        (-33.95923, 0.946, 1.55957),
        (55.64474, 5.45201, None),
        (-70.30859, 1.99514, 1.6236),
        (-43.18161, d25, None),  # 25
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
