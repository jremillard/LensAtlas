"""Ultra-high resolution reducing lens, 1/100, f/1.0, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 95.704  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-13.168, 0.289, 1.72),  # 1
    (-5.556, 0.036, None),
    (1.422, 0.17, 1.51742),
    (1.189, 0.647, None),
    (2.686, 0.215, 1.51633),  # 5
    (1.48, 4.94, None),
    (-40.089, 0.838, 1.51633),
    (-1.34, 0.126, 1.80518),
    (-2.542, 0.104, None),
    (2.191, 0.37, 1.6516),  # 10
    (-13.79, 0.014, None),
    (1.503, 0.156, 1.80518),
    (1.201, 0.605, 1.6583),
    (2.731, 0.014, None),
    (1.214, 0.437, 1.7495),  # 15
    (0.749, 0.5155532, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_a"] = focal_length(build(ROWS[0:6]))
out["f_b"] = focal_length(build(ROWS[6:16]))
print(json.dumps(out))
