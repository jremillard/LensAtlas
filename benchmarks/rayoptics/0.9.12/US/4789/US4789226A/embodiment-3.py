"""Zoom lens, 13 elements, 51.75 to 241.25 mm, f/5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d23
    1: (2.733, 35.896, 13.443, 39.68655),
    2: (24.335, 20.406, 7.299, 60.09424),
    3: (50.233, 0.535, 5.002, 81.04553),
}


def rows(d5, d12, d17, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (111.361, 2.8, 1.84666),  # 1
        (67.753, 7.0, 1.48749),
        (0.0, 0.1, None),
        (88.37, 5.7, 1.51742),
        (-1294.543, d5, None),  # 5
        (-178.326, 1.5, 1.7725),
        (36.631, 5.0, None),
        (-53.997, 1.51, 1.7859),
        (78.31, 1.84, None),
        (66.355, 5.4, 1.7847),  # 10
        (-51.596, 1.6, 1.7725),
        (-202.724, d12, None),
        (146.837, 3.8, 1.67003),
        (-80.269, 0.1, None),
        (34.08, 7.6, 1.48749),  # 15
        (-60.335, 1.7, 1.71737),
        (70.612, d17, None),
        (37.699, 5.0, 1.48749),
        (107.922, 28.76, None),
        (72.285, 5.0, 1.53172),  # 20
        (-63.118, 3.0, None),
        (-26.315, 1.5, 1.7725),
        (-112.16, d23, None),  # 23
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
