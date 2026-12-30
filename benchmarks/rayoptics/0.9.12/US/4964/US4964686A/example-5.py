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
    (5032.0, 2.6, 1.49171),  # 1
    (-8.086, 9.05, None),
    (8.086, 2.6, 1.49171),
    (-5032.0, 29.78, None),
    (10.078, 0.8, 1.84666),  # 5
    (6.343, 0.15, None),
    (6.986, 2.45, 1.49171),
    (-11.8, 25.07, None),
    (11.091, 2.4, 1.49171),
    (-5032.0, 23.13, None),  # 10
    (144.93, 1.8, 1.49171),
    (-20.709, 0.15, None),
    (20.709, 1.8, 1.49171),
    (-144.93, 0.0, None),  # 14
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
out["fp"] = focal_length(build(ROWS[6:8]))
out["fn"] = focal_length(build(ROWS[4:6]))
print(json.dumps(out))
