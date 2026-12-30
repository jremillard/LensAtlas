"""Zoom lens, 18 elements, 12.734 to 72.682 mm, f/2.2 to 3.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.64  # no value depends on it
DISTANCE = 594.08  # of the object

POSITIONS = {  # d7, d14, d19, d24, d33
    1: (0.041, 44.537, 0.686, 6.007, 40.473),
    2: (3.593, 39.255, 2.13, 6.292, 40.473),
    3: (7.501, 31.084, 8.296, 4.389, 40.473),
    4: (10.782, 23.798, 13.384, 3.307, 40.473),
    5: (12.805, 18.589, 17.246, 2.631, 40.473),
    6: (14.345, 14.117, 20.308, 2.501, 40.473),
}


def rows(d7, d14, d19, d24, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (47.091, 1.5, 1.80518),
        (28.5, 7.5, 1.54739),
        (270.106, 0.2, None),  # 5
        (26.942, 5.2, 1.62041),
        (91.449, d7, None),
        (62.736, 1.0, 1.713),
        (15.069, 3.0, None),
        (41.51, 1.0, 1.77279),  # 10
        (18.905, 3.5, None),
        (-37.673, 1.0, 1.7495),
        (15.5, 3.8, 1.80518),
        (-119.439, d14, None),
        (71.001, 3.0, 1.49782),  # 15
        (-20.0, 1.0, 1.80518),
        (-33.601, 0.2, None),
        (30.577, 2.7, 1.49782),
        (-278.221, d19, None),
        (502.459, 2.5, 1.80518),  # 20
        (-16.0, 1.0, 1.59319),
        (21.384, 4.0, None),
        (-11.69, 1.0, 1.59319),
        (-50.51, d24, None),
        (-41.055, 2.0, 1.62041),  # 25
        (-23.001, 0.2, None),
        (-85.053, 1.0, 1.80518),
        (27.072, 5.5, 1.49782),
        (-33.575, 0.2, None),
        (74.549, 4.0, 1.49782),  # 30
        (-56.592, 0.2, None),
        (61.637, 5.2, 1.49782),
        (-37.751, d33, None),  # 33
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["m_4"] = abs(magnification(lens))
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["m_5"] = abs(magnification(lens))
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["m_6"] = abs(magnification(lens))
print(json.dumps(out))
