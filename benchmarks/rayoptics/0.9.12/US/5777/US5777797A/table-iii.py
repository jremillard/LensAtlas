"""Endoscope objective for a bundle of glass fibers, field 120 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.3133, 1.8155),  # 1
    (0.5506, 0.2506, None),
    (2.3066, 0.7911, 1.80518),
    (0.0, 0.0392, None),
    (0.0, 0.6579, 1.713),  # 5
    (-1.0824, 0.1801, None),
    (0.0, 0.8224, 1.62041),
    (-0.8263, 0.3133, 1.80517),
    (-1.6009, 0.4627, None),
    (0.0, 2.3497, 1.55919),  # 10
    (0.0, 0.0, None),  # 11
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
out["f_rear"] = focal_length(build(ROWS[4:9]))
out["image_height"] = None  # this program cannot calculate it
print(json.dumps(out))
