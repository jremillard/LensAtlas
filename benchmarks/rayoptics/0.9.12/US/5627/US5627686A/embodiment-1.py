"""Camera lens, 7 elements, 85 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d14
    1: (1e10, 1.0, 17.0, 38.208912),
    2: (2516.6, 1.1732, 13.3628, 41.672912),
    3: (737.29, 1.5505, 5.4428, 49.215712),
}


def rows(d2, d6, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (49.7281, 11.1, 1.7481),  # 1
        (255.5724, d2, None),
        (41.6456, 7.6, 1.80218),
        (63.2919, 4.0, None),
        (147.1509, 2.4, 1.73038),  # 5
        (27.5278, d6, None),
        (54.0728, 3.6, 1.80454),
        (191.9587, 5.3, None),
        (-47.881, 2.0, 1.69895),
        (70.7529, 3.3, None),  # 10
        (-75.9563, 9.9, 1.80218),
        (-52.8729, 0.2, None),
        (88.9017, 7.1, 1.80218),
        (-82.5631, d14, None),  # 14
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
