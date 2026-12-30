"""Projection lens, 13 elements, 16.03 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (45.471, 3.17, 1.6968),  # 1
    (203.309, 0.2, None),
    (37.994, 1.2, 1.80518),
    (11.654, 5.28, None),
    (-420.334, 1.2, 1.62041),  # 5
    (19.939, 9.07, None),
    (86.923, 1.2, 1.8061),
    (31.779, 2.01, None),
    (119.688, 4.5, 1.80518),
    (-26.561, 6.09, None),  # 10
    (-19.081, 4.7, 1.5168),
    (-16.622, 19.02, None),
    (80.583, 4.5, 1.5168),
    (-22.326, 1.6, None),
    (-19.155, 1.2, 1.8042),  # 15
    (20.348, 6.3, 1.5168),
    (-33.804, 3.24, None),
    (46.138, 6.27, 1.497),
    (-24.018, 0.37, None),
    (43.383, 1.2, 1.834),  # 20
    (15.496, 6.77, 1.5168),
    (356.731, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),
    (0.0, 3.0, 1.48745),  # 25
    (0.0, 0.6193562, None),  # 26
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
