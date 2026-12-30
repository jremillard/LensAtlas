"""Camera lens, 8 elements, 100 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d6, d15
    1: (1e10, 20.45, 51.691525),
    2: (999.74, 8.65, 63.491525),
}


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (55.492, 9.55, 1.6968),  # 1
        (272.701, 0.18, None),
        (43.272, 6.22, 1.618),
        (69.167, 5.86, None),
        (134.352, 2.37, 1.6727),  # 5
        (31.963, d6, None),
        (55.743, 3.85, 1.7725),
        (149.341, 6.54, None),
        (-64.353, 5.4, 1.68893),
        (69.176, 3.63, None),  # 10
        (-72.361, 2.13, 1.64769),
        (67.813, 8.28, 1.834),
        (-53.03, 0.12, None),
        (86.312, 3.9, 1.7859),
        (-1007.015, d15, None),  # 15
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
