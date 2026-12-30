"""Telephoto lens, 8 elements, 291.01 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d12, d14
    1: (8.0, 56.67, 80.862368),
    2: (9.06, 55.61, 80.862564),
    3: (22.49, 42.18, 80.864489),
}


def rows(d9, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (171.912, 8.09, 1.48749),  # 1
        (-1504.536, 0.5, None),
        (73.414, 12.0, 1.43875),
        (1674.109, 2.73, None),
        (5346.467, 3.5, 1.8044),  # 5
        (240.885, 39.64, None),
        (59.222, 2.5, 1.74999),
        (32.298, 9.31, 1.497),
        (434.058, d9, None),
        (-905.46, 5.71, 1.80518),  # 10
        (-104.036, 2.2, 1.57517),
        (40.921, d12, None),
        (-52.885, 3.5, 1.76867),
        (-47.477, d14, None),  # 14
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
