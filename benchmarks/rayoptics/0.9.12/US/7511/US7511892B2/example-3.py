"""Magnifying endoscope objective, 13 elements, up to 2.99 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.066  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.55, 0.28, 0.05, 3.25),
    2: (1.76, 0.56, 0.42, 2.6),
    3: (0.02, 2.62, 0.56, 0.4),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.28, 1.88814),  # 1
        (1.1135, 0.568, None),
        (0.0, 0.482, 1.51564),
        (0.0, 0.164, None),
        (-11.5354, 1.199, 1.48915),  # 5
        (-1.5937, 0.017, None),
        (-3.2477, 0.735, 1.48915),
        (-1.1248, 0.446, 1.85504),
        (-1.7087, 0.016, None),
        (17.6407, 0.807, 1.48915),  # 10
        (-1.2021, 0.2, 2.01169),
        (-1.7365, 0.16, None),
        (0.0, d13, None),
        (-1.299, 0.16, 1.6052),
        (391.5031, 0.589, 1.70442),  # 15
        (-1.5298, d16, None),
        (-4.2334, 0.2, 1.56606),
        (2.0245, d18, None),
        (13.6209, 1.0, 1.49846),
        (-3.4492, 0.047, None),  # 20
        (3.7872, 0.612, 1.48915),
        (12.6718, 0.096, None),
        (2.6412, 1.325, 1.48915),
        (-9.4908, 0.144, None),
        (-6.8639, 0.327, 1.93429),  # 25
        (3.2569, 0.886, None),
        (0.0, 0.311, 1.52498),
        (0.0, 0.789, None),
        (0.0, 1.166, 1.51825),
        (0.0, 0.0, None),  # 30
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
