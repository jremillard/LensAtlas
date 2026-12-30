"""Zoom lens, 8 elements, 10 to 25 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.5  # no value depends on it

POSITIONS = {  # d2, d6, d8, d24
    1: (0.6, 0.8, 16.845, 0.1320574),
    2: (9.009, 1.648, 7.588, 0.1319617),
    3: (16.145, 0.8, 1.3, 0.1320668),
}


def rows(d2, d6, d8, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (31.4963, 3.1, 1.6968),  # 1
        (0.0, d2, None),
        (90.9077, 0.9, 1.6968),
        (12.225, 2.1, None),
        (-25.9153, 0.9, 1.6968),  # 5
        (34.6067, d6, None),
        (25.4759, 1.8, 1.84666),
        (0.0, d8, None),
        (0.0, 1.5, None),
        (12.1366, 5.0, 1.7725),  # 10
        (-17.8647, 0.25, None),
        (-11.8425, 1.0, 1.78472),
        (11.8425, 3.8357, None),
        (75.7918, 3.2, 1.7859),
        (-14.5977, 0.15, None),  # 15
        (53.2554, 2.2, 1.7859),
        (-72.7609, 4.6, None),
        (0.0, 9.4, 1.51633),
        (0.0, 5.1, 1.54771),
        (0.0, 0.9, None),  # 20
        (0.0, 0.7, 1.51633),
        (0.0, 0.31, None),
        (0.0, 0.6, 1.48749),
        (0.0, d24, None),  # 24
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
