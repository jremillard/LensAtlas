"""Zoom lens, 19 elements, 36 to 342 mm, f/4 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d14, d22, d25, d33
    1: (1.69, 45.88, 8.04, 43.12, 74.16555),
    2: (42.42, 28.03, 47.52, 12.14, 74.19616),
    3: (69.58, 5.78, 73.84, 1.81, 74.41423),
}


def rows(d5, d14, d22, d25, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (155.05, 4.0, 1.72047),  # 1
        (77.6, 14.0, 1.497),
        (-507.72, 0.1, None),
        (67.03, 8.0, 1.497),
        (233.39, d5, None),  # 5
        (135.96, 2.0, 1.883),
        (25.09, 8.0, None),
        (-60.4, 2.7, 1.84666),
        (-40.19, 1.5, 1.883),
        (198.83, 1.2, None),  # 10
        (59.81, 7.0, 1.84666),
        (-59.81, 1.4, None),
        (-42.37, 1.5, 1.883),
        (18662.74, d14, None),
        (0.0, 0.0, None),  # 15
        (155.24, 4.3, 1.48749),
        (-96.4, 0.1, None),
        (489.85, 4.3, 1.48749),
        (-89.0, 0.1, None),
        (293.03, 6.7, 1.51112),  # 20
        (-40.95, 1.91, 1.80518),
        (-83.55, d22, None),
        (-93.73, 4.42, 1.80518),
        (-34.18, 2.1, 1.883),
        (-2348.17, d25, None),  # 25
        (-3723.52, 2.4, 1.72825),
        (135.33, 8.0, 1.618),
        (-58.98, 0.1, None),
        (101.7, 8.0, 1.51112),
        (-200.63, 10.0, None),  # 30
        (-64.39, 3.0, 1.80518),
        (-142.83, 6.5, 1.48749),
        (-115.95, d33, None),  # 33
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
