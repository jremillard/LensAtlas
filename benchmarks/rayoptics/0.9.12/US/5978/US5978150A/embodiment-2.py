"""Camera lens, 16 elements, 14.9 to 84.6 mm, f/2.1 to 3.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.74  # no value depends on it
DISTANCE = 691.628  # of the object

POSITIONS = {  # d7, d14, d18, d23, d30
    1: (0.543, 48.147, 1.839, 12.305, 37.421),
    2: (3.956, 42.642, 4.495, 11.741, 37.421),
    3: (10.03, 31.759, 10.602, 10.442, 37.421),
    4: (12.457, 26.834, 13.775, 9.768, 37.421),
    5: (16.772, 16.733, 21.123, 8.206, 37.421),
    6: (18.669, 11.607, 24.828, 7.729, 37.421),
}


def rows(d7, d14, d18, d23, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (95.149, 1.8, 1.80518),
        (32.5, 7.5, 1.6935),
        (450.818, 0.2, None),  # 5
        (35.766, 5.0, 1.67025),
        (128.037, d7, None),
        (52.414, 1.2, 1.744),
        (18.713, 5.8, None),
        (-78.828, 1.1, 1.74443),  # 10
        (33.009, 5.0, 1.80518),
        (-61.573, 1.0, None),
        (-70.0, 1.0, 1.77279),
        (48.774, d14, None),
        (85.366, 2.4, 1.49782),  # 15
        (-51.796, 0.2, None),
        (26.828, 2.2, 1.49782),
        (135.689, d18, None),
        (-125.126, 2.4, 1.80518),
        (-22.0, 1.0, 1.6172),  # 20
        (42.781, 3.0, None),
        (-17.301, 1.0, 1.6228),
        (-263.797, d23, None),
        (-66.992, 3.5, 1.77279),
        (-20.832, 0.2, None),  # 25
        (-123.185, 5.5, 1.49782),
        (-15.5, 1.0, 1.80518),
        (-40.78, 0.2, None),
        (28.524, 4.0, 1.49782),
        (-141.037, d30, None),  # 30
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
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["magnification_3"] = magnification(lens)
table = rows(*POSITIONS[4])
lens = build(table, distance=DISTANCE)
out["magnification_4"] = magnification(lens)
table = rows(*POSITIONS[5])
lens = build(table, distance=DISTANCE)
out["magnification_5"] = magnification(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
