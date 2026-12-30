"""Magnifying endoscope objective, 8 elements, up to 2.55 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.052  # no value depends on it

POSITIONS = {  # object distance, d8, d10, d13
    1: (15.2, 1.519, 0.387, 0.514),
    2: (2.4, 0.325, 0.869, 1.226),
    3: (0.03, 0.163, 0.191, 2.066),
}


def rows(d8, d10, d13):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (1.0723, 1.276, None),
        (0.0, 0.38, 1.52287),
        (0.0, 0.591, None),
        (3.6296, 0.55, 1.72916),  # 5
        (-2.1059, 0.058, None),
        (-2.2092, 0.2, 1.69895),
        (1.8163, d8, None),
        (3.0143, 0.449, 1.7725),
        (-3.2808, d10, None),  # 10
        (2.1665, 0.35, 1.883),
        (8.4246, 0.06, None),
        (0.0, d13, None),
        (-1.3735, 0.18, 1.84666),
        (4.4844, 0.495, None),  # 15
        (1.7886, 0.193, 1.92286),
        (1.1613, 0.328, None),
        (1.849, 0.88, 1.883),
        (0.0, 0.683, None),
        (0.0, 0.4, 1.514),  # 20
        (0.0, 0.2, None),
        (0.0, 0.6, 1.51633),
        (0.0, 0.0, None),  # 23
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
out["m_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
print(json.dumps(out))
