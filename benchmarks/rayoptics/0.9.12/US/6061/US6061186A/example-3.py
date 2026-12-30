"""Zoom lens, 19 elements, 28.71 to 205.03 mm, f/4.49 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d22, d28, d35
    1: (1.0, 30.0, 18.95, 1.09, 41.054955),
    2: (32.67, 12.76, 15.82, 7.95, 55.906088),
    3: (60.11, 0.7, 15.85, 9.24, 61.199139),
}


def rows(d5, d13, d22, d28, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, index."""
    return [
        (166.98, 2.5, 1.84665),  # 1
        (84.52, 10.5, 1.48749),
        (-343.93, 0.12, None),
        (69.59, 6.0, 1.69679),
        (216.54, d5, None),  # 5
        (53.25, 1.8, 1.77249),
        (17.94, 8.89, None),
        (-49.0, 1.4, 1.77249),
        (38.84, 0.15, None),
        (30.05, 5.2, 1.84665),  # 10
        (-68.74, 1.48, None),
        (-30.99, 1.4, 1.8348),
        (-519.16, d13, None),
        (0.0, 1.0, None),
        (80.29, 3.0, 1.51633),  # 15
        (-131.52, 0.2, None),
        (55.91, 3.8, 1.51453),
        (-26.1, 1.3, 1.834),
        (-66.48, 0.2, None),
        (18.74, 3.3, 1.51453),  # 20
        (45.21, 1.2, 1.834),
        (21.05, d22, None),
        (391.54, 4.7, 1.60342),
        (-26.86, 1.43, None),
        (-20.67, 1.8, 1.84665),  # 25
        (-39.82, 0.2, None),
        (105.27, 4.4, 1.48749),
        (-42.84, d28, None),
        (38.88, 1.8, 1.69679),
        (19.92, 2.5, 1.80518),  # 30
        (21.96, 4.28, None),
        (238.17, 1.8, 1.84665),
        (100.92, 0.2, None),
        (26.09, 3.5, 1.48749),
        (40.89, d35, None),  # 35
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
