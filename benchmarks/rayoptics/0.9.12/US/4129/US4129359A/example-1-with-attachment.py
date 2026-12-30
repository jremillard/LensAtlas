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
    (2.3245, 0.0678, 1.62004),
    (-0.5623, 0.0194, 1.883),
    (0.36152, 0.0, None),
    (0.36152, 0.1453, 1.62004),
    (-0.44218, 0.0586, None),  # 15
    (-0.50757, 0.0194, 1.7725),
    (3.1625, 0.1234, None),
    (0.62789, 0.1453, 1.51835),
    (-0.7331, 0.0039, None),
    (-1.1643, 0.0252, 1.7725),  # 20
    (1.1361, 0.7477141, None),  # 21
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
