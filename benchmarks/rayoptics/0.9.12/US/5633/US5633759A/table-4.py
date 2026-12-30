"""Zoom lens, 12 elements, 102.6 to 391.1 mm, f/4.6 to 6.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d17, d22
    1: (4.0, 52.349, 31.682, 37.027761),
    2: (40.951, 27.963, 19.117, 70.061287),
    3: (83.231, 3.801, 0.999, 111.442762),
}


def rows(d5, d9, d17, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (188.993, 2.5, 1.85),  # 1
        (88.006, 8.0, 1.4931),
        (-210.439, 0.2, None),
        (79.791, 4.6, 1.48749),
        (276.324, d5, None),  # 5
        (-84.282, 1.4, 1.713),
        (65.658, 4.35, None),
        (86.94, 2.4, 1.7552),
        (-352.847, d9, None),
        (-554.394, 1.5, 1.84666),  # 10
        (48.833, 2.7, None),
        (256.48, 3.0, 1.5927),
        (-81.803, 1.4, None),
        (80.485, 2.4, 1.5168),
        (-253.109, 0.1, None),  # 15
        (50.413, 4.5, 1.48749),
        (-60.077, d17, None),
        (195.848, 1.2, 1.7545),
        (33.636, 3.3, None),
        (-222.323, 3.2, 1.67339),  # 20
        (-26.697, 1.2, 1.6968),
        (429.991, d22, None),  # 22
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
