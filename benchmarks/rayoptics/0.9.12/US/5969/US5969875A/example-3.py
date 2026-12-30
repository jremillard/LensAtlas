"""Projection lens for a liquid crystal projector, 11 elements, 24.74 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (80.59, 14.8, 1.51633),  # 1
    (-635.78, 0.2, None),
    (50.74, 3.2, 1.60311),
    (28.56, 14.22, None),
    (-81.18, 2.5, 1.60311),  # 5
    (28.33, 9.73, None),
    (-2841.95, 6.0, 1.51633),
    (-49.86, 10.06, None),
    (-45.19, 2.0, 1.7859),
    (45.19, 3.5, None),  # 10
    (65.34, 8.5, 1.84666),
    (-65.34, 8.9, None),
    (-27.75, 9.95, 1.60311),
    (-31.43, 14.2, None),
    (-171.95, 2.5, 1.84666),  # 15
    (46.32, 11.8, 1.6968),
    (-64.7, 0.2, None),
    (97.85, 6.55, 1.6968),
    (-129.69, 15.0, None),
    (0.0, 59.0, None),  # 20
    (32.36, 8.0, 1.51633),
    (0.0, 9.4513, None),  # 22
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
out["f2"] = focal_length(build(ROWS[20:22]))
out["f1"] = focal_length(build(ROWS[0:19]))
print(json.dumps(out))
