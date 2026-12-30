"""Lens for measuring light directions, 4.794 mm, up to 80.5 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-5.075, 5.384, 1.8467),  # 1
    (-7.259, 0.2, None),
    (-14.509, 4.535, 1.7995),
    (-12.05, 0.2, None),
    (-57.464, 4.386, 1.834),  # 5
    (-24.879, 40.0, None),
    (72.754, 10.0, 1.7729),
    (-169.608, 14.427, None),
    (50.168, 10.0, 1.8216),
    (24.704, 18.833, None),  # 10
    (48.264, 6.568, 1.8467),
    (-2727.39, 89.588, None),
    (0.0, 1.0, None),
    (-20.861, 10.0, 1.7292),
    (-8.89, 10.0, 1.8467),  # 15
    (-23.838, 0.2, None),
    (40.85, 2.32, 1.755),
    (-116.183, 25.0, None),
    (0.0, 15.041, None),  # 19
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["fB1"] = None  # this program cannot calculate it
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
