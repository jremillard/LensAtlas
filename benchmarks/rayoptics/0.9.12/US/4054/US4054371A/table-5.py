"""Zoom lens, 11 elements, 26.511 to 53.022 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d11, d13, d21
    1: (0.493, 22.987, 3.834, 33.73277),
    2: (20.493, 2.987, 3.834, 33.7335),
}


def rows(d6, d11, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (79.888, 1.0, 1.48749),  # 1
        (40.538, 6.0, None),
        (-33.408, 1.0, 1.48749),
        (35.505, 0.5, None),
        (44.434, 2.577, 1.58267),  # 5
        (183.286, d6, None),
        (127.766, 4.6, 1.62041),
        (-27.179, 1.0, 1.80518),
        (-51.099, 0.101, None),
        (49.983, 2.859, 1.6779),  # 10
        (-76.962, d11, None),
        (-39.175, 1.0, 1.48749),
        (46.117, d13, None),
        (0.0, 7.85, 1.5168),
        (0.0, 0.5, None),  # 15
        (27.203, 1.7, 1.72124),
        (-64.008, 4.7, None),
        (-17.657, 1.0, 1.74),
        (32.968, 1.8, None),
        (445.167, 2.342, 1.6935),  # 20
        (-15.553, d21, None),  # 21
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
