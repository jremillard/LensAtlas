"""Telephoto lens, 13 elements, 195 mm, f/1.84. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d16, d23
    1: (1e10, 5.5, 15.5239, 59.460973),
    2: (1679.5, 15.0995, 5.9244, 59.442073),
}


def rows(d10, d16, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (104.204, 20.0, 1.49782),  # 1
        (-630.89, 0.3, None),
        (88.701, 21.0, 1.49782),
        (-270.095, 4.0, 1.7481),
        (128.345, 15.39, None),  # 5
        (71.441, 8.0, 1.44679),
        (174.32, 1.0, None),
        (74.005, 3.0, 1.7481),
        (34.121, 15.0, 1.49782),
        (126.546, d10, None),  # 10
        (-957.711, 4.8, 1.80454),
        (-100.138, 3.0, 1.51454),
        (55.554, 8.0, None),
        (-109.151, 6.0, 1.80384),
        (-51.923, 3.0, 1.6228),  # 15
        (54.98, d16, None),
        (0.0, 1.2, None),
        (111.154, 4.5, 1.7481),
        (-121.699, 2.7, None),
        (-49.128, 3.0, 1.72825),  # 20
        (-104.898, 8.0, None),
        (413.276, 5.0, 1.64),
        (-69.215, d23, None),  # 23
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
