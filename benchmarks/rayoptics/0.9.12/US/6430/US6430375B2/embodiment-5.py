"""Viewfinder with relay lens for a reflex camera, magnification 0.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (105.0, 7.4, 1.56883),  # 1
    (0.0, 0.0, None),
    (0.0, 115.862, 1.56883),
    (0.0, 1.5, None),
    (14.695, 3.331, 1.72916),  # 5
    (-32.759, 2.02, None),
    (-10.179, 1.3, 1.80518),
    (35.639, 2.301, None),
    (-15.438, 3.047, 1.804),
    (-10.931, 0.2, None),  # 10
    (132.147, 2.656, 1.7725),
    (-36.027, 0.2, None),
    (35.926, 5.459, 1.7725),
    (-21.292, 3.962, None),
    (-11.231, 1.5, 1.7859),  # 15
    (51.84, 4.549, None),
    (-28.584, 7.0, 1.7859),
    (-13.909, 10.914, None),
    (-51.359, 3.377, 1.85),
    (-24.627, 0.2, None),  # 20
    (40.205, 3.952, 1.7),
    (-161.366, 0.15, None),
    (17.323, 1.0, 1.84666),
    (10.581, 16.578, None),
    (-64.954, 4.804, 1.7725),  # 25
    (-11.45, 1.0, 1.6398),
    (-22.086, 0.0, None),  # 27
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
out["f_relay"] = focal_length(build(ROWS[4:18]))
out["f_magnifier"] = focal_length(build(ROWS[18:27]))
out["f_relay_negative"] = focal_length(build(ROWS[14:16]))
out["f_magnifier_negative"] = focal_length(build(ROWS[22:24]))
print(json.dumps(out))
