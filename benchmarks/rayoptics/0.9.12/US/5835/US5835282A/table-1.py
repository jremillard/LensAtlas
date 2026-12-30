"""Zoom lens, 15 elements, 76.5 to 147 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d22, d24, d27
    1: (4.21, 37.61, 16.4, 9.64, 43.49492),
    2: (18.08, 24.16, 15.11, 10.94, 42.96575),
    3: (28.02, 1.19, 2.26, 23.79, 56.07501),
}


def rows(d8, d13, d22, d24, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (112.69, 6.64, 1.74809),  # 1
        (853.82, 0.1, None),
        (100.0, 6.24, 1.49782),
        (452.8, 10.38, None),
        (-1222.5, 3.5, 1.79504),  # 5
        (123.32, 1.0, None),
        (144.17, 5.62, 1.49782),
        (-312.94, d8, None),
        (-442.98, 3.72, 1.86074),
        (-75.83, 2.0, 1.64),  # 10
        (73.35, 5.98, None),
        (-62.76, 2.0, 1.6968),
        (203.9, d13, None),
        (0.0, 2.0, None),
        (-302.2, 2.0, 1.80518),  # 15
        (72.83, 7.6, 1.67024),
        (-70.86, 0.1, None),
        (157.84, 3.51, 1.8041),
        (-293.04, 0.1, None),
        (49.28, 11.34, 1.67024),  # 20
        (105.73, 3.97, 1.79504),
        (88.56, d22, None),
        (-1040.7, 3.0, 1.603),
        (43.53, d24, None),
        (168.71, 2.0, 1.79504),  # 25
        (63.56, 5.89, 1.8041),
        (-88.28, d27, None),  # 27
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
