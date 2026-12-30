"""Microfilm camera lens 54.4 mm, F/6, for 14 to 36 times smaller pictures. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d20
    1: (775.7, 43.786),
    2: (1101.59, 42.619),
    3: (1319.5, 42.167),
    4: (1965.0, 41.417),
}


def rows(d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.523),  # 1
        (0.0, 0.5, None),
        (52.317, 2.45, 1.51742),
        (23.982, 14.47, None),
        (24.69, 5.88, 1.51835),  # 5
        (16.85, 3.61, None),
        (26.243, 11.16, 1.757),
        (-27.309, 2.98, 1.52642),
        (240.89, 3.19, None),
        (0.0, 0.77, None),  # 10
        (-42.191, 1.14, 1.72022),
        (19.868, 5.62, 1.67003),
        (47.991, 1.75, None),
        (67.586, 2.29, 1.67003),
        (0.0, 3.15, 1.67),  # 15
        (-22.259, 7.82, None),
        (-17.305, 1.04, 1.67),
        (-24.324, 0.5, None),
        (0.0, 3.81, 1.523),
        (0.0, d20, None),  # 20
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
out["f"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
out["magnification_1"] = magnification(lens)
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
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
out["magnification_4"] = magnification(lens)
print(json.dumps(out))
