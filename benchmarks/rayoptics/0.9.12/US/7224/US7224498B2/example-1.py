"""Zoom lens for document scanners, 8 elements, 31.67 to 49.85 mm, f/5.41 to 7.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d19
    1: (25.331, 7.041, 14.67),
    2: (2.013, 1.613, 43.447),
}


def rows(d4, d13, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (3718.199, 2.0, 1.834),  # 1
        (29.332, 6.92, None),
        (31.269, 3.69, 1.84666),
        (59.256, d4, None),
        (25.443, 3.44, 1.58913),  # 5
        (-142.037, 0.2, None),
        (17.326, 3.25, 1.60311),
        (45.871, 0.56, None),
        (-149.911, 5.82, 1.6727),
        (13.299, 1.8, None),  # 10
        (0.0, 0.32, None),
        (18.091, 3.42, 1.48749),
        (-56.815, d13, None),
        (-33.7, 6.04, 1.80518),
        (-24.938, 6.87, None),  # 15
        (-12.702, 4.7, 1.74949),
        (-24.0, -0.2, None),
        (0.0, 0.7, 1.51633),
        (0.0, d19, None),  # 19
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
