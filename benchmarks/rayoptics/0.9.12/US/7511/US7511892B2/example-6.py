"""Magnifying endoscope objective, 9 elements, up to 2.32 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.091  # no value depends on it

POSITIONS = {  # object distance, d9, d13, d15
    1: (20.0, 0.5, 3.602, 0.1),
    2: (2.0, 1.091, 2.384, 0.727),
    3: (0.25, 3.044, 0.184, 0.998),
}


def rows(d9, d13, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.36, 1.88814),  # 1
        (1.1268, 0.73, None),
        (0.0, 0.62, 1.51564),
        (0.0, 1.379, None),
        (7.6809, 0.991, 1.48915),  # 5
        (-2.165, 0.02, None),
        (6.4186, 0.834, 1.64254),
        (-1.8148, 0.2, 2.01169),
        (-4.2665, d9, None),
        (0.0, 0.03, None),  # 10
        (-24.8289, 0.2, 1.6052),
        (1.3187, 0.237, 1.69417),
        (2.3305, d13, None),
        (13.1694, 0.996, 1.48915),
        (-3.5702, d15, None),  # 15
        (3.4634, 1.058, 1.49846),
        (-20.8439, 0.42, 1.93429),
        (7.6387, 2.22, None),
        (0.0, 0.4, 1.52498),
        (0.0, 1.0, None),  # 20
        (0.0, 0.6, 1.50801),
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
