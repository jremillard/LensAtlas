"""Zoom lens, 11 elements, 28.98 to 48.3 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d22
    1: (30.49, 37.90508),
    2: (13.84, 43.61086),
    3: (0.92, 50.99043),
}


def rows(d8, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (87.236, 4.3, 1.8044),  # 1
        (146.29, 0.1, None),
        (71.286, 2.3, 1.79952),
        (21.332, 8.9, None),
        (-145.246, 1.9, 1.61272),  # 5
        (39.945, 1.36, None),
        (34.035, 4.51, 1.8044),
        (341.904, d8, None),
        (111.555, 2.8, 1.6968),
        (-93.07, 2.72, None),  # 10
        (27.305, 6.81, 1.6968),
        (-660.765, 0.1, None),
        (154.016, 3.2, 1.7432),
        (-1831.62, 2.38, None),
        (-36.118, 1.93, 1.7495),  # 15
        (34.322, 1.5, None),
        (5343.39, 1.93, 1.80518),
        (45.48, 1.79, None),
        (-90.193, 2.59, 1.6779),
        (-32.206, 0.19, None),  # 20
        (193.22, 3.18, 1.51633),
        (-24.97, d22, None),  # 22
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
