"""Camera lens with a 2x extending attachment behind it. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.1  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.75095, 0.062, 1.8061),  # 1
    (2.8513, 0.0058, None),
    (0.41975, 0.1532, 1.60342),
    (0.0, 0.0291, 1.7552),
    (0.29326, 0.2576, None),  # 5
    (-0.28668, 0.0213, 1.72825),
    (8.7237, 0.0969, 1.8061),
    (-0.37713, 0.0019, None),
    (5.4811, 0.0581, 1.8061),
    (-0.89548, 0.018, None),  # 10
    (0.88916, 0.0678, 1.59551),
    (-0.70293, 0.0194, 1.883),
    (0.36473, 0.0136, None),
    (0.41664, 0.1163, 1.61293),
    (-0.39847, 0.0194, None),  # 15
    (-0.47409, 0.0194, 1.7725),
    (1.50314, 0.1801, None),
    (0.6812, 0.1686, 1.50657),
    (-0.68208, 0.0029, None),
    (-1.28661, 0.0252, 1.7725),  # 20
    (1.09957, 0.739145, None),  # 21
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
out["f_a"] = focal_length(build(ROWS[10:21]))
print(json.dumps(out))
