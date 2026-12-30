"""Monocular, 7.7 times, 21 mm, prior art. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (46.291, 4.4, 1.5163),  # 1
    (-35.123, 2.1, 1.6199),
    (-153.46, 28.833, None),
    (0.0, 8.0, None),
    (0.0, 19.99, 1.5163),  # 5
    (0.0, 0.5, None),
    (0.0, 35.72, 1.5163),
    (0.0, 9.296, None),
    (123.59, 1.3, 1.80608),
    (10.304, 6.1, 1.5891),  # 10
    (-14.356, 0.45, None),
    (13.614, 3.9, 1.6568),
    (-35.617, 11.3, None),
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
out["fob"] = focal_length(build(ROWS[0:3]))
out["foc"] = focal_length(build(ROWS[8:13]))
out["angular_magnification"] = None  # this program cannot calculate it
print(json.dumps(out))
