"""Telephoto lens, 6 elements, 105 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d2, d6, d12
    1: (1e10, 5.0, 30.0, 52.774316),
    2: (3100.497, 5.0, 25.2089, 57.565286),
    3: (3100.497, 5.2, 25.3702, 57.204029),
    4: (3100.497, 4.9, 25.1293, 57.744924),
}


def rows(d2, d6, d12):
    """Surfaces 1 to 12: radius (0 is flat), thickness, index."""
    return [
        (48.0, 10.0, 1.670249),  # 1
        (446.083, d2, None),
        (38.635, 7.5, 1.6935),
        (66.09, 2.5, None),
        (255.958, 3.0, 1.68893),  # 5
        (26.161, d6, None),
        (-31.507, 3.0, 1.71736),
        (-111.66, 4.0, None),
        (-94.587, 4.8, 1.76684),
        (-40.03, 0.2, None),  # 10
        (112.887, 4.8, 1.796681),
        (-157.361, d12, None),  # 12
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
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_3"] = magnification(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_4"] = magnification(lens)
out["bf_4"] = focus(lens)
print(json.dumps(out))
