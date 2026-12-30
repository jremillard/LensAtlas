"""Zoom lens, 13 elements, 71 to 149.16 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d13, d23
    1: (1.48, 31.25, 8.88, 36.947285),
    2: (21.02, 17.56, 3.02, 36.951948),
    3: (32.16, 1.16, 8.28, 36.961322),
}


def rows(d5, d10, d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (97.98, 2.4, 1.80518),  # 1
        (57.81, 7.03, 1.60311),
        (-1549.25, 0.15, None),
        (116.1, 3.5, 1.51633),
        (3437.5, d5, None),  # 5
        (-329.59, 1.5, 1.72),
        (45.94, 4.62, None),
        (-51.74, 1.5, 1.63854),
        (48.68, 3.3, 1.80518),
        (-380.86, d10, None),  # 10
        (140.44, 5.1, 1.50137),
        (-33.42, 1.5, 1.80518),
        (-54.65, d13, None),
        (30.35, 4.0, 1.49831),
        (99.94, 0.15, None),  # 15
        (34.13, 2.6, 1.49831),
        (70.93, 0.79, None),
        (156.07, 1.6, 1.80518),
        (67.3, 37.93, None),
        (-16.63, 1.6, 1.66672),  # 20
        (-37.23, 0.15, None),
        (96.41, 3.3, 1.59551),
        (-103.32, d23, None),  # 23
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
