"""Zoom lens, 10 elements, 98.7 to 233.4 mm, f/8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d5, d12, d17
    1: (671.463256, 2.56, 59.22, 170.511843),
    2: (650.824263, 22.06, 39.72, 192.256925),
    3: (628.225444, 39.06, 22.72, 214.480447),
    4: (611.887901, 57.06, 4.72, 230.835337),
}


def rows(d5, d12, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (144.161, 2.63, 1.71736),  # 1
        (81.871, 12.74, 1.49782),
        (-438.104, 0.1, None),
        (72.32, 7.0, 1.49782),
        (171.932, d5, None),  # 5
        (608.486, 1.41, 1.59319),
        (26.822, 7.05, None),
        (-1192.859, 4.53, 1.71736),
        (-98.582, 1.61, 1.59319),
        (51.421, 2.01, None),  # 10
        (37.428, 5.23, 1.717),
        (99.739, d12, None),
        (42.298, 21.26, 1.49782),
        (49.126, 8.6, None),
        (124.928, 8.0, 1.51454),  # 15
        (-23.509, 2.0, 1.6727),
        (-53.188, d17, None),  # 17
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
out["m_1"] = abs(magnification(lens))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = abs(magnification(lens))
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = abs(magnification(lens))
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_4"] = abs(magnification(lens))
print(json.dumps(out))
