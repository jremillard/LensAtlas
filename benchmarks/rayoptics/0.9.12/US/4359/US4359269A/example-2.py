"""Zoom copying lens, F/5.7, 244.5 to 255.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d14, d18
    1: (450.463, 3.0, 3.0, 450.463),
    2: (538.075, 15.939, 15.939, 336.974),
    3: (353.486, 12.646, 12.646, 528.15),
}


def rows(d4, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (106.058, 4.0, 1.58913),  # 1
        (53.925, 5.09, None),
        (54.457, 8.0, 1.56883),
        (84.252, d4, None),
        (52.141, 9.5, 1.6968),  # 5
        (102.23, 8.13, 1.60342),
        (40.624, 5.0, None),
        (69.007, 4.5, 1.6516),
        (136.414, 29.84, None),
        (-136.414, 4.5, 1.6516),  # 10
        (-69.007, 5.0, None),
        (-40.624, 8.13, 1.60342),
        (-102.23, 9.5, 1.6968),
        (-52.141, d14, None),
        (-84.252, 8.0, 1.56883),  # 15
        (-54.457, 5.09, None),
        (-53.925, 4.0, 1.58913),
        (-106.058, d18, None),  # 18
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
