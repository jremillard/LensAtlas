"""Reproduction lens, 9 elements, 33.572 to 198.1 mm, f/7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d8, d12, d18
    1: (41.5156, 52.187, 18.0, 30.50435),
    2: (65.4507, 12.292, 33.958, 30.50442),
    3: (92.0454, 1.653, 18.0, 30.50443),
}


def rows(d8, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (-49.137, 1.87, 1.5168),  # 1
        (-12.272, 0.7, None),
        (-12.195, 2.5, 1.84666),
        (-23.547, 1.0, None),
        (-50.417, 1.93, 1.67),  # 5
        (-24.133, 0.1, None),
        (63.671, 1.8, 1.713),
        (-272.371, d8, None),
        (126.438, 2.0, 1.7552),
        (-29.829, 0.5, None),  # 10
        (-29.417, 1.0, 1.67003),
        (20.662, d12, None),
        (49.829, 3.0, 1.5168),
        (-85.673, 0.12, None),
        (39.994, 3.7, 1.5168),  # 15
        (-22.776, 1.0, None),
        (-23.672, 1.0, 1.84666),
        (-80.11, d18, None),  # 18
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
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
