"""Zoom lens, 20 elements, 35.9 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d15, d27, d30, d38
    1: (3.12, 48.27, 17.2, 5.79, 41.5, 46.512403),
    2: (33.06, 23.5, 8.2, 43.81, 37.06, 46.543434),
    3: (62.99, 4.27, 4.1, 81.84, 22.19, 46.489006),
}


def rows(d5, d14, d15, d27, d30, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (114.19, 3.2, 1.80518),  # 1
        (78.12, 9.0, 1.43387),
        (-373.42, 0.1, None),
        (64.29, 5.5, 1.49782),
        (166.17, d5, None),  # 5
        (126.27, 2.0, 1.883),
        (24.49, 8.7, None),
        (-67.3, 2.5, 1.84666),
        (-52.0, 1.0, 1.883),
        (140.3, 1.0, None),  # 10
        (49.94, 6.5, 1.84666),
        (-51.67, 1.5, None),
        (-39.11, 1.5, 1.883),
        (355.48, d14, None),
        (0.0, d15, None),  # 15
        (132.71, 4.0, 1.51633),
        (-129.59, 0.11, None),
        (70.7, 4.21, 1.51633),
        (47461.89, 0.11, None),
        (50.35, 5.26, 1.51633),  # 20
        (141.76, 1.03, None),
        (139.5, 4.13, 1.84666),
        (39.61, 3.1, None),
        (173.01, 4.13, 1.51118),
        (-122.88, 0.1, None),  # 25
        (84.41, 4.13, 1.51118),
        (-746.49, d27, None),
        (-88.41, 2.98, 1.883),
        (100.0, 3.86, 1.80518),
        (-345.13, d30, None),  # 30
        (1472.04, 6.0, 1.51633),
        (-40.27, 0.1, None),
        (93.85, 5.0, 1.51118),
        (-137.58, 2.94, None),
        (-43.03, 2.0, 1.8061),  # 35
        (75.27, 0.5, None),
        (124.66, 5.0, 1.51118),
        (-71.07, d38, None),  # 38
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
print(json.dumps(out))
