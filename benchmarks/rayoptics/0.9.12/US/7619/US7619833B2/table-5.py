"""Projection lens, 14 elements, 15.94 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (41.824, 3.72, 1.5168),  # 1
    (335.99, 0.2, None),
    (27.888, 1.2, 1.834),
    (10.481, 5.91, None),
    (-97.181, 1.2, 1.7725),  # 5
    (25.62, 2.96, None),
    (-45.642, 1.57, 1.834),
    (14.612, 7.47, 1.7725),
    (-44.323, 0.64, None),
    (459.729, 4.57, 1.80518),  # 10
    (-30.997, 6.13, None),
    (-19.852, 3.78, 1.497),
    (-16.96, 23.91, None),
    (-1492.142, 2.98, 1.62299),
    (-27.713, 1.69, None),  # 15
    (-18.689, 1.01, 1.7725),
    (19.818, 6.0, 1.56883),
    (-36.23, 1.34, None),
    (42.059, 6.47, 1.497),
    (-23.719, 0.2, None),  # 20
    (41.378, 1.2, 1.834),
    (15.94, 6.98, 1.48749),
    (-588.204, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6371001, None),  # 27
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
