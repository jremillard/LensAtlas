"""Viewfinder, angular magnification 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (5458.52, 2.6, 1.49171),  # 1
    (-8.01, 9.09, None),
    (8.01, 2.6, 1.49171),
    (-5458.52, 32.92, None),
    (17.72, 0.8, 1.84666),  # 5
    (7.24, 2.6, 1.6968),
    (-20.84, 27.93, None),
    (12.13, 2.4, 1.49171),
    (0.0, 22.07, None),
    (389.49, 1.8, 1.49171),  # 10
    (-19.15, 0.15, None),
    (19.15, 1.8, 1.49171),
    (-389.49, 0.0, None),  # 13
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
out["fe"] = focal_length(build(ROWS[9:13]))
out["ft"] = focal_length(build(ROWS[0:4]))
out["fr"] = focal_length(build(ROWS[4:7]))
print(json.dumps(out))
