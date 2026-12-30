"""Camera lens, 19 elements, 17 to 112.4 mm, f/2.6 to 4.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.85  # no value depends on it
DISTANCE = 794.086  # of the object

POSITIONS = {  # d7, d14, d19, d25, d34
    1: (3.405, 48.65, 2.489, 6.31, 49.449),
    2: (6.65, 43.57, 4.837, 5.796, 49.449),
    3: (12.496, 33.589, 10.131, 4.638, 49.449),
    4: (16.845, 25.257, 14.979, 3.773, 49.449),
    5: (19.123, 19.988, 19.016, 2.726, 49.449),
    6: (22.237, 12.034, 24.911, 1.671, 49.449),
}


def rows(d7, d14, d19, d25, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 2.0, None),
        (99.583, 1.5, 1.80518),
        (39.261, 6.9, 1.62374),
        (-335.344, 0.2, None),  # 5
        (33.85, 4.6, 1.65844),
        (78.216, d7, None),
        (52.841, 1.0, 1.74443),
        (20.153, 4.5, None),
        (-62.504, 1.0, 1.77279),  # 10
        (37.515, 0.2, None),
        (23.622, 4.8, 1.80518),
        (500.0, 1.0, 1.744),
        (24.406, d14, None),
        (77.436, 3.2, 1.49782),  # 15
        (-19.5, 1.0, 1.80518),
        (-30.337, 0.2, None),
        (32.435, 2.8, 1.49782),
        (-472.313, d19, None),
        (-64.184, 2.7, 1.80518),  # 20
        (-17.0, 1.0, 1.62041),
        (49.02, 3.5, None),
        (-15.418, 1.0, 1.74443),
        (15.3, 3.2, 1.79504),
        (-272.887, d25, None),  # 25
        (-41.768, 2.1, 1.79668),
        (-28.23, 0.2, None),
        (-80.47, 1.0, 1.80518),
        (29.443, 5.0, 1.49782),
        (-28.89, 0.2, None),  # 30
        (56.211, 3.9, 1.49782),
        (-60.103, 0.2, None),
        (144.157, 3.8, 1.49782),
        (-40.06, d34, None),  # 34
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
