"""Viewfinder, angular magnification 0.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (33.14, 2.0, 1.49171),  # 1
    (-9.63, 9.43, None),
    (7.79, 4.28, 1.49171),
    (0.0, 31.4, None),
    (25.85, 0.72, 1.84666),  # 5
    (7.24, 2.43, 1.7725),
    (-22.44, 29.0, None),
    (10.62, 3.2, 1.49171),
    (0.0, 24.86, None),
    (0.0, 1.5, 1.49171),  # 10
    (-20.0, 0.15, None),
    (20.0, 1.5, 1.49171),
    (0.0, 16.0, None),
    (0.0, 0.0, None),  # 14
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
out["ft"] = focal_length(build(ROWS[0:4]))
out["fr"] = focal_length(build(ROWS[4:7]))
out["ff"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
