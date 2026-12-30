"""Magnifying endoscope objective, 10 elements, up to 2.59 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.08  # no value depends on it

POSITIONS = {  # object distance, d7, d11, d16
    1: (20.0, 0.14, 4.546, 1.011),
    2: (2.08, 1.36, 3.326, 1.011),
    3: (0.077, 2.786, 0.184, 2.727),
}


def rows(d7, d11, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.88814),  # 1
        (1.1827, 2.328, None),
        (8.5962, 1.38, 1.48915),
        (-2.8362, 0.12, None),
        (4.1544, 0.2, 2.01169),  # 5
        (1.819, 0.68, 1.64254),
        (-4.9515, d7, None),
        (0.0, 0.14, None),
        (-20.3306, 0.155, 1.6052),
        (1.227, 0.258, 1.69417),  # 10
        (2.505, d11, None),
        (16.1532, 0.771, 1.48915),
        (-4.5944, 0.02, None),
        (3.8109, 0.24, 1.85504),
        (2.6212, 1.24, 1.49846),  # 15
        (-15.5195, d16, None),
        (7.5027, 0.42, 1.93429),
        (4.3063, 1.57, None),
        (0.0, 0.6, 1.52498),
        (0.0, 0.4, None),  # 20
        (0.0, 1.0, 1.51825),
        (0.0, 0.0, None),  # 22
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
