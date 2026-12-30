"""Zoom lens, 14 elements, 81.002 to 195.953 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d25
    1: (2.932, 37.343, 12.0, 44.89679),
    2: (25.152, 23.058, 0.85, 44.89718),
    3: (39.432, 0.85, 11.993, 44.89662),
}


def rows(d5, d10, d13, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (227.118, 3.0, 1.80518),  # 1
        (88.134, 7.1, 1.58913),
        (-190.34, 0.12, None),
        (84.001, 4.0, 1.58913),
        (258.137, d5, None),  # 5
        (-434.491, 1.65, 1.713),
        (59.585, 3.42, None),
        (-70.381, 1.65, 1.713),
        (38.256, 4.1, 1.80518),
        (270.377, d10, None),  # 10
        (103.961, 1.7, 1.64769),
        (34.8, 6.2, 1.58913),
        (-127.335, d13, None),
        (39.67, 4.4, 1.51633),
        (164.427, 0.6, None),  # 15
        (45.831, 3.2, 1.51633),
        (83.201, 11.4, None),
        (-676.679, 2.5, 1.74),
        (81.229, 31.9, None),
        (240.235, 3.6, 1.60729),  # 20
        (-67.781, 5.2, None),
        (-25.661, 2.0, 1.6228),
        (-232.607, 0.12, None),
        (52.78, 3.1, 1.60729),
        (230.978, d25, None),  # 25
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
