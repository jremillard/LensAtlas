"""Endoscope objective, 6 elements, 1 mm, f/4.14. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.1916, 1.883),  # 1
    (0.8922, 0.7185, None),
    (0.0, 0.479, 1.53172),
    (0.0, 0.1311, None),
    (4.2672, 0.8033, 1.5927),  # 5
    (-1.0861, 0.1437, 1.53113),
    (-1.7294, 0.3832, None),
    (-2.0397, 0.2277, 1.53113),
    (2.8566, 0.6946, None),
    (2.9876, 0.4431, 1.6223),  # 10
    (-0.6606, 0.1437, 1.80518),
    (-1.2579, 0.1214, None),
    (0.0, 0.1198, 1.51633),
    (0.0, 4.5503, 1.8061),
    (0.0, 0.6991345, None),  # 15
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
out["f_g1"] = focal_length(build(ROWS[0:2]))
print(json.dumps(out))
