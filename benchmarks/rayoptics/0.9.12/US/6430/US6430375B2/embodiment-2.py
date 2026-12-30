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
    (14.971, 3.207, 1.72916),  # 5
    (-36.905, 2.294, None),
    (-10.478, 1.5, 1.80518),
    (33.118, 2.412, None),
    (-11.639, 1.615, 1.7725),
    (-10.768, 0.2, None),  # 10
    (-35.956, 3.041, 1.7725),
    (-15.493, 0.2, None),
    (25.845, 5.562, 1.7725),
    (-25.845, 6.347, None),
    (-11.365, 1.5, 1.79952),  # 15
    (131.954, 3.426, None),
    (-27.97, 5.772, 1.7725),
    (-13.576, 9.0, None),
    (48.202, 4.369, 1.834),
    (-48.202, 7.8, None),  # 20
    (29.978, 1.0, 1.84666),
    (11.701, 2.905, None),
    (39.076, 3.347, 1.7725),
    (-39.076, 6.275, None),
    (-21.839, 6.727, 1.7725),  # 25
    (-10.4, 1.0, 1.62004),
    (-17.988, 0.0, None),  # 27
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
out["f_magnifier_negative"] = focal_length(build(ROWS[20:22]))
print(json.dumps(out))
