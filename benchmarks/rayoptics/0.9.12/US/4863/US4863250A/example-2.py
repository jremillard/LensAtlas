"""Laser scanning lens, 7 elements, 750.7 mm, f/50. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-110.0, 26.03, 1.51454),  # 1
    (-937.216, 7.54, None),
    (-323.053, 38.0, 1.48749),
    (-191.602, 1.0, None),
    (1120.729, 30.98, 1.6485),  # 5
    (-204.127, 27.63, None),
    (2032.027, 38.0, 1.6968),
    (-1505.848, 50.89, None),
    (-202.801, 13.0, 1.80518),
    (-442.114, 640.44, None),  # 10
    (0.0, 71.04, 1.51633),
    (-1113.82, 8.0, None),
    (1113.82, 71.04, 1.51633),
    (0.0, 139.1863, None),  # 14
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
