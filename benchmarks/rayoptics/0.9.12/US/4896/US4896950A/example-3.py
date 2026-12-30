"""Zoom lens, 20 elements, 35.9 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d15, d27, d30, d38
    1: (2.82, 59.82, 3.87, 4.72, 57.53, 39.266053),
    2: (35.56, 26.99, 4.4, 45.02, 44.14, 39.276596),
    3: (62.34, 4.63, 3.91, 77.99, 29.61, 39.2534),
}


def rows(d5, d14, d15, d27, d30, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, index."""
    return [
        (99.91, 3.08, 1.76182),  # 1
        (69.29, 9.0, 1.43387),
        (-1081.81, 0.14, None),
        (70.6, 5.78, 1.497),
        (286.56, d5, None),  # 5
        (153.47, 1.91, 1.883),
        (24.17, 8.43, None),
        (-74.17, 1.14, 1.883),
        (49.1, 2.85, 1.80518),
        (160.0, 0.19, None),  # 10
        (44.76, 7.17, 1.84666),
        (-57.4, 1.87, None),
        (-40.93, 1.31, 1.883),
        (202.06, d14, None),
        (0.0, d15, None),  # 15
        (103.68, 4.0, 1.50137),
        (-138.79, 0.11, None),
        (71.0, 4.21, 1.49388),
        (542.0, 0.11, None),
        (48.25, 5.26, 1.48749),  # 20
        (191.39, 1.03, None),
        (151.79, 4.13, 1.84666),
        (38.62, 3.1, None),
        (243.36, 4.13, 1.51118),
        (-118.07, 0.1, None),  # 25
        (66.89, 4.13, 1.51118),
        (-702.77, d27, None),
        (-131.13, 3.08, 1.883),
        (77.0, 3.99, 1.80518),
        (2511.27, d30, None),  # 30
        (-322.1, 6.5, 1.50657),
        (-37.2, 0.1, None),
        (198.29, 6.5, 1.48749),
        (-74.31, 2.75, None),
        (-35.53, 2.29, 1.8061),  # 35
        (-167.6, 0.1, None),
        (29.79, 4.03, 1.51633),
        (31.51, d38, None),  # 38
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
