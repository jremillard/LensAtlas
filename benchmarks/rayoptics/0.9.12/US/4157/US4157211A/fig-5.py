"""Zoom lens for a television camera, f = 15.3 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.76  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (172.36, 4.0, 1.80518),  # 1
    (77.73, 1.2, None),
    (78.88, 17.0, 1.60311),
    (-350.23, 0.2, None),
    (74.78, 10.25, 1.60311),  # 5
    (280.66, 0.82, None),
    (138.98, 1.5, 1.713),
    (25.29, 8.42, None),
    (-35.7, 1.5, 1.713),
    (27.17, 5.0, 1.80518),  # 10
    (235.35, 63.25, None),
    (-38.58, 1.25, 1.7725),
    (50.59, 4.0, 1.80518),
    (-1267.41, 3.5, None),
    (911.99, 4.75, 1.7725),  # 15
    (-36.97, 0.2, None),
    (92.57, 7.5, 1.48749),
    (-30.19, 1.5, 1.80518),
    (-131.0, 0.2, None),
    (44.48, 3.75, 1.60311),  # 20
    (374.88, 41.1, None),
    (29.473, 1.5, 1.80518),
    (17.937, 6.5, None),
    (23.124, 6.0, 1.713),
    (0.0, 20.92463, None),  # 25
]


def build(table, distance=1e10, front=1.0):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["group_front_f"] = focal_length(build(ROWS[0:14]))
out["group_middle_f"] = focal_length(build(ROWS[14:21]))
out["group_rear_f"] = focal_length(build(ROWS[21:25]))
print(json.dumps(out))
