"""Telephoto lens, 12 elements, 300.01 mm, f/4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (110.73, 9.77, 1.497),  # 1
    (-510.269, 0.3, None),
    (57.369, 12.57, 1.43387),
    (1394.565, 1.18, None),
    (10136.539, 3.7, 1.834),  # 5
    (115.744, 37.37, None),
    (168.672, 5.54, 1.80518),
    (-89.513, 2.8, 1.72),
    (45.421, 4.12, None),
    (2561.735, 2.2, 1.7725),  # 10
    (109.647, 4.0, None),
    (88.666, 6.3, 1.618),
    (-147.726, 0.1, None),
    (46.879, 8.31, 1.51454),
    (-103.724, 2.2, 1.80518),  # 15
    (202.199, 7.64, None),
    (-4599.857, 3.4, 1.58144),
    (-78.37, 6.8, None),
    (-71.385, 2.1, 1.7725),
    (55.106, 24.2, None),  # 20
    (67.323, 3.5, 1.6727),
    (215.688, 82.855204, None),  # 22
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
