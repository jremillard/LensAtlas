"""Telephoto lens, 9 elements, 400 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d11, d17
    1: (1e10, 4.5, 78.500654),
    2: (2550.0, 31.37, 51.630654),
}


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (113.63, 9.6, 1.497),  # 1
        (-2093.97, 0.8, None),
        (84.269, 7.5, 1.497),
        (210.158, 35.9, None),
        (-2640.102, 3.5, 1.834),  # 5
        (59.019, 1.8, None),
        (47.386, 7.1, 1.497),
        (408.156, 45.9, None),
        (105.049, 4.6, 1.5927),
        (-36.694, 2.0, 1.804),  # 10
        (967.72, d11, None),
        (181.217, 2.0, 1.7725),
        (49.519, 32.0, None),
        (65.512, 5.2, 1.64769),
        (-133.424, 6.9, None),  # 15
        (-165.639, 2.2, 1.8061),
        (96.913, d17, None),  # 17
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
print(json.dumps(out))
