"""Fisheye lens, 8 elements, 15.4 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.77  # no value depends on it

POSITIONS = {  # object distance, d14, d17
    1: (1e10, 0.05, 37.999449),
    2: (453.6264, 0.3253, 38.510656),
}


def rows(d14, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (66.028, 1.96, 1.67025),  # 1
        (12.061, 8.0, None),
        (59.825, 2.95, 1.73038),
        (300.32, 0.98, None),
        (223.777, 1.96, 1.64),  # 5
        (17.224, 4.9, None),
        (62.981, 9.8, 1.72825),
        (-171.273, 2.94, None),
        (0.0, 1.8, 1.5168),
        (0.0, 0.78, None),  # 10
        (20.191, 3.9, 1.4645),
        (21.788, 1.65, None),
        (-76.172, 2.8, 1.4645),
        (-17.891, d14, None),
        (42.043, 7.36, 1.48749),  # 15
        (-13.281, 1.0, 1.86074),
        (-21.946, d17, None),  # 17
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
out["m_2"] = magnification(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
