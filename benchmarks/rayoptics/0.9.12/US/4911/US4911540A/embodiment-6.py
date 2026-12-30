"""Zoom lens, 7 elements, 10 to 20 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d22
    1: (0.6, 0.8, 11.155, 0.1625526),
    2: (5.732, 1.123, 5.7, 0.1621873),
    3: (10.455, 0.8, 1.3, 0.1625445),
}


def rows(d2, d6, d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (25.2347, 3.2, 1.6968),  # 1
        (0.0, d2, None),
        (0.0, 0.9, 1.6968),
        (10.2522, 2.1, None),
        (-23.26, 0.9, 1.49216),  # 5
        (15.1177, d6, None),
        (12.8008, 2.3, 1.58362),
        (0.0, d8, None),
        (0.0, 1.5, None),
        (10.8749, 2.4, 1.7725),  # 10
        (-21.2632, 0.25, None),
        (-10.4033, 3.9402, 1.84666),
        (10.4033, 0.3877, None),
        (17.5504, 2.5, 1.85026),
        (-9.8636, 4.0, None),  # 15
        (0.0, 9.4, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),  # 20
        (0.0, 0.6, 1.48749),
        (0.0, d22, None),  # 22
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
