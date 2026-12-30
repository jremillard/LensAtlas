"""Magnifying endoscope objective, 13 elements, up to 2.92 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.06  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18
    1: (15.0, 0.23, 0.05, 3.35),
    2: (1.33, 0.23, 0.92, 2.49),
    3: (0.02, 3.19, 0.22, 0.22),
}


def rows(d13, d16, d18):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.88814),  # 1
        (0.9665, 0.568, None),
        (0.0, 0.48, 1.51564),
        (0.0, 0.214, None),
        (-5.91, 0.808, 1.48915),  # 5
        (-1.307, 0.02, None),
        (-1.6595, 0.88, 1.48915),
        (-1.0864, 0.269, 1.85504),
        (-1.5285, 0.016, None),
        (4.2597, 0.645, 1.48915),  # 10
        (-1.428, 0.2, 2.01169),
        (-2.1072, 0.06, None),
        (0.0, d13, None),
        (-1.7184, 0.16, 1.6052),
        (2.1085, 0.768, 1.59667),  # 15
        (-1.7891, d16, None),
        (-10.6213, 0.2, 1.56606),
        (2.1389, d18, None),
        (3.6629, 1.003, 1.49846),
        (-7.965, 0.047, None),  # 20
        (3.4408, 0.507, 1.48915),
        (7.1498, 0.042, None),
        (2.9775, 1.209, 1.48915),
        (-7.0513, 0.199, None),
        (-4.0321, 0.327, 1.93429),  # 25
        (5.1945, 0.56, None),
        (0.0, 0.31, 1.52498),
        (0.0, 0.781, None),
        (0.0, 1.2, 1.50801),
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
