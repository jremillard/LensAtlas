"""Macro telephoto lens, 9 elements, 68.595 to 100 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d12, d15
    1: (5.2012, 23.9514, 57.92752),
    2: (43.7838, 4.7219, 57.92753),
}


def rows(d7, d12, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (48.068, 3.29, 1.48749),  # 1
        (-746.918, 0.101, None),
        (37.358, 2.024, 1.69895),
        (22.056, 5.062, 1.48749),
        (159.043, 3.821, None),  # 5
        (18.191, 2.024, 1.72342),
        (16.497, d7, None),
        (-72.392, 1.265, 1.48749),
        (51.498, 1.648, None),
        (-137.953, 2.024, 1.834),  # 10
        (-35.673, 1.012, 1.48749),
        (48.844, d12, None),
        (127.841, 1.265, 1.80518),
        (53.848, 2.024, 1.6968),
        (-73.034, d15, None),  # 15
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
