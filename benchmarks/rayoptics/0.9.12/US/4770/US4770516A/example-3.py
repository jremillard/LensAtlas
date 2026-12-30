"""Camera lens, 9 elements, 100.46 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11
    1: (1e10, 2.0),
    2: (140.63, 32.0),
}


def rows(d11):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (61.428, 4.003, 1.804),  # 1
        (-828.516, 0.15, None),
        (34.419, 4.0, 1.83481),
        (84.536, 4.046, None),
        (1726.841, 1.5, 1.78472),  # 5
        (27.243, 7.784, None),
        (-27.071, 1.8, 1.72825),
        (-92.45, 3.632, 1.834),
        (-34.908, 0.15, None),
        (149.627, 3.777, 1.7725),  # 10
        (-60.691, d11, None),
        (124.956, 3.182, 1.80518),
        (-65.902, 0.485, None),
        (-66.592, 1.5, 1.883),
        (34.039, 23.902, None),  # 15
        (42.722, 3.984, 1.51633),
        (106.221, 40.319885, None),  # 17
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
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
