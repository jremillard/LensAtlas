"""Viewfinder with two image planes, 15 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 43.48, 1.51633),  # 1
    (0.0, 1.45, None),
    (769.013, 1.0, 1.834),
    (12.444, 4.0, 1.54739),
    (-27.782, 0.15, None),  # 5
    (37.282, 1.7, 1.51633),
    (-123.684, 1.5, None),
    (0.0, 23.0, 1.51633),
    (0.0, 1.5, None),
    (418.588, 2.2, 1.60311),  # 10
    (-23.049, 0.15, None),
    (14.155, 1.0, 1.80518),
    (8.482, 4.2, 1.60311),
    (65.792, 22.53, None),
    (-9.12, 1.0, 1.7725),  # 15
    (0.0, 0.65, None),
    (0.0, 1.53, 1.51633),
    (0.0, 0.6, None),
    (0.0, 4.5, 1.804),
    (-9.999, 20.0, None),  # 20
    (-13.541, 2.5, 1.60311),
    (-12.77, 0.15, None),
    (-83.756, 3.3, 1.60311),
    (-33.338, 0.15, None),
    (21.625, 4.6, 1.60311),  # 25
    (-17.208, 1.0, 1.71736),
    (74.842, 0.0, None),  # 27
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
out["f_eyepiece"] = focal_length(build(ROWS[18:27]))
print(json.dumps(out))
