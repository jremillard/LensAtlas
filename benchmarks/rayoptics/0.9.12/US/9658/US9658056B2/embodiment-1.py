"""Projection lens for measuring shapes with light patterns, 12 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.6  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-2038.69, 1.2, 1.62),  # 1
    (20.45, 12.49, None),
    (69.67, 3.77, 1.755),
    (-45.06, 0.5, None),
    (31.87, 2.49, 1.755),  # 5
    (72.98, 1.88, None),
    (23.65, 1.2, 1.487),
    (7.94, 6.95, None),
    (-18.15, 5.0, 1.742),
    (-9.48, 0.01, 1.742),  # 10
    (-9.48, 1.2, 1.755),
    (-58.97, 1.5, None),
    (228.53, 2.31, 1.487),
    (-15.19, -0.5, None),
    (0.0, 14.72, None),  # 15
    (0.0, 1.2, 1.755),
    (41.86, 1.62, None),
    (-191.32, 3.3, 1.744),
    (-23.82, 0.5, None),
    (32.72, 3.65, 1.744),  # 20
    (-88.66, 2.13, None),
    (0.0, 23.64, 1.517),
    (0.0, 2.0, None),
    (0.0, 1.05, 1.507),
    (0.0, 1.11, None),  # 25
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
out["fA"] = focal_length(build(ROWS[0:2]))
out["fB"] = focal_length(build(ROWS[2:4]))
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
