"""Zoom lens, 15 elements, 7.76 to 72.4 mm, f/1.4 to 1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 0.39  # no value depends on it

POSITIONS = {  # d5, d11, d13, d28
    1: (1.2, 36.1, 1.3, 6.576055),
    2: (23.1, 9.5, 6.0, 6.565125),
    3: (34.3, 3.7, 0.7, 6.455049),
}


def rows(d5, d11, d13, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (89.137, 1.7, 1.80518),  # 1
        (41.405, 10.32, 1.60311),
        (-661.316, 0.1, None),
        (41.605, 6.58, 1.713),
        (141.945, d5, None),  # 5
        (81.378, 1.2, 1.804),
        (9.936, 4.95, None),
        (-21.19, 1.1, 1.7725),
        (34.501, 0.1, None),
        (23.5, 3.17, 1.84666),  # 10
        (-71.594, d11, None),
        (-28.2741, 1.2, 1.6968),
        (-284.279, d13, None),
        (0.0, 0.5, 1.51633),
        (0.0, 4.1, None),  # 15
        (-235.189, 3.84, 1.6968),
        (-26.688, 0.1, None),
        (36.983, 3.41, 1.6228),
        (-1191.7, 0.1, None),
        (20.267, 5.8, 1.516331),  # 20
        (-51.145, 1.5, 1.84666),
        (73.836, 16.09, None),
        (12.523, 1.2, 1.84666),
        (8.831, 1.19, None),
        (12.284, 3.65, 1.48749),  # 25
        (-65.951, 1.0, None),
        (0.0, 4.7, 1.49782),
        (0.0, d28, None),  # 28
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
