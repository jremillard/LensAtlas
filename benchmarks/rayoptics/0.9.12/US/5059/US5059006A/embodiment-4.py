"""Zoom lens, 11 elements, 36 to 102 mm, f/3.23 to 7.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d21
    1: (12.81, 10.61, 5.138388),
    2: (8.737, 3.299, 27.2396),
    3: (1.797, 0.877, 54.86638),
}


def rows(d4, d14, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-63.501, 1.4, 1.755),  # 1
        (21.952, 1.14, None),
        (23.546, 4.59, 1.64769),
        (4362.477, d4, None),
        (21.613, 3.52, 1.713),  # 5
        (-36.888, 0.7, 1.84666),
        (-69.139, 0.9, None),
        (0.0, 0.8, None),
        (17.576, 2.08, 1.56384),
        (70.297, 0.81, None),  # 10
        (-40.979, 3.7, 1.834),
        (15.26, 2.4, None),
        (31.032, 2.56, 1.56384),
        (-21.541, d14, None),
        (-50.059, 3.645, 1.5168),  # 15
        (-18.012, 2.553, None),
        (-18.504, 2.429, 1.8042),
        (51.579, 5.212, 1.76182),
        (-48.629, 3.235, None),
        (-19.945, 1.324, 1.64),  # 20
        (-73.626, d21, None),  # 21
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
