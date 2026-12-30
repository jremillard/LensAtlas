"""Camera lens, 9 elements, 200.02 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d7, d10
    1: (1e10, 12.48, 46.6),
    2: (8116.6, 16.88, 42.2),
    3: (1143.7, 49.98, 9.09),
}


def rows(d7, d10):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (289.585, 9.91, 1.618),  # 1
        (-615.872, 0.2, None),
        (95.402, 9.28, 1.618),
        (167.703, 0.2, None),
        (55.448, 11.47, 1.804),  # 5
        (99.24, 4.5, 1.69895),
        (41.359, d7, None),
        (-2728.426, 4.63, 1.80518),
        (-383.573, 4.0, 1.48749),
        (84.727, d10, None),  # 10
        (-105.821, 5.0, 1.71736),
        (89.702, 13.0, 1.6968),
        (-128.014, 30.0, None),
        (240.43, 11.0, 1.8061),
        (-240.43, 94.110732, None),  # 15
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
