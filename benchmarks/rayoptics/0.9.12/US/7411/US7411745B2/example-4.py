"""Telephoto lens, 12 elements, 195 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d15, d22
    1: (1e10, 5.1, 10.4923, 59.848993),
    2: (1685.4, 14.3665, 1.2258, 59.878493),
}


def rows(d10, d15, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (112.373, 14.0, 1.44679),  # 1
        (634.973, 0.3, None),
        (100.557, 18.0, 1.44679),
        (2343.087, 0.3, None),
        (84.18, 17.0, 1.44679),  # 5
        (-509.858, 4.0, 1.72),
        (123.04, 16.59, None),
        (62.303, 3.0, 1.744),
        (32.7, 16.0, 1.49782),
        (114.57, d10, None),  # 10
        (492.13, 3.0, 1.5186),
        (39.547, 9.0, None),
        (-129.752, 6.0, 1.80454),
        (-38.25, 3.0, 1.6968),
        (88.691, d15, None),  # 15
        (0.0, 1.2, None),
        (154.926, 4.2, 1.6968),
        (-121.58, 2.4, None),
        (-52.065, 3.0, 1.75692),
        (-89.553, 5.0, None),  # 20
        (141.244, 5.4, 1.64),
        (-87.541, d22, None),  # 22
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
