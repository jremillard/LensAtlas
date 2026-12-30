"""Zoom lens, 12 elements, 36 to 97 mm, f/3.6 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d18, d22
    1: (0.6, 18.5, 10.0, 38.73795),
    2: (7.989, 9.152, 8.3, 49.78221),
    3: (15.809, 1.861, 7.1, 58.26549),
}


def rows(d5, d13, d18, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (73.361, 3.5, 1.6968),  # 1
        (126.727, 0.1, None),
        (43.958, 1.2, 1.84666),
        (28.169, 8.5, 1.6968),
        (182.209, d5, None),  # 5
        (81.163, 1.3, 1.67),
        (14.454, 5.5, None),
        (-140.019, 1.0, 1.67),
        (29.775, 0.1, None),
        (21.595, 3.15, 1.80518),  # 10
        (154.105, 1.8, None),
        (-33.009, 1.0, 1.67),
        (-186.185, d13, None),
        (-507.64, 2.5, 1.62135),
        (-34.024, 0.15, None),  # 15
        (17.485, 6.0, 1.51454),
        (-23.105, 4.0, 1.80741),
        (57.327, d18, None),
        (364.87, 4.0, 1.66608),
        (-20.606, 4.0, None),  # 20
        (-14.158, 1.5, 1.8075),
        (-23.398, d22, None),  # 22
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
