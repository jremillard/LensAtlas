"""Magnifying endoscope objective, 12 elements, up to 3 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.058  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.55, 0.07, 0.02, 3.58),
    2: (1.5, 0.07, 2.1, 1.51),
    3: (0.02, 3.18, 0.3, 0.22),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.28, 1.88814),  # 1
        (0.8023, 0.568, None),
        (0.0, 0.482, 1.51564),
        (0.0, 0.097, None),
        (-4.8631, 0.713, 1.48915),  # 5
        (-1.1167, 0.02, None),
        (-1.4293, 0.88, 1.48915),
        (-1.1493, 0.269, 1.85504),
        (-1.6087, 0.016, None),
        (4.1584, 0.805, 1.48915),  # 10
        (-1.2835, 0.2, 2.01169),
        (-1.8713, 0.16, None),
        (0.0, d13, None),
        (-4.2096, 0.16, 1.6052),
        (1.3676, 0.73, 1.59667),  # 15
        (-8.0776, d16, None),
        (48.2526, 0.2, 1.56606),
        (2.7107, d18, None),
        (4.6936, 0.997, 1.49846),
        (-5.7816, 0.04, None),  # 20
        (2.6061, 1.658, 1.48915),
        (-6.0493, 0.22, None),
        (-4.2191, 0.327, 1.93429),
        (7.3794, 1.06, None),
        (0.0, 0.6, 1.51825),  # 25
        (0.0, 0.231, None),
        (0.0, 0.8, 1.50801),
        (0.0, 0.0, None),  # 28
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
