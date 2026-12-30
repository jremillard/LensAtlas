"""Zoom lens, 10 elements, 39 to 103.42 mm, f/3.5 to 8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d5, d8, d13, d19
    1: (3.0, 2.5, 2.98, 11.82, 7.220561),
    2: (11.64, 4.65, 0.84, 0.72, 56.12712),
}


def rows(d4, d5, d8, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (98.66, 1.5, 1.84666),  # 1
        (57.57, 1.0, None),
        (22.81, 2.0, 1.48749),
        (90.45, d4, None),
        (0.0, d5, None),  # 5
        (-13.55, 1.0, 1.51633),
        (10.22, 4.52, 1.58267),
        (-19.87, d8, None),
        (-80.16, 1.5, 1.51633),
        (-37.21, 0.12, None),  # 10
        (55.02, 4.4, 1.51633),
        (-10.11, 1.1, 1.84666),
        (-19.58, d13, None),
        (-45.42, 3.0, 1.84666),
        (-19.03, 0.12, None),  # 15
        (-26.61, 1.2, 1.6968),
        (181.75, 5.5, None),
        (-14.54, 1.5, 1.713),
        (-55.95, d19, None),  # 19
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
print(json.dumps(out))
