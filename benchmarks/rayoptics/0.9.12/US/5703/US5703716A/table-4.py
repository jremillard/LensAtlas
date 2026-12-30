"""Relay lens to use small-camera sensors with film lenses, 8 elements, 0.184 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.58  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 5.2, 1.90864),  # 1
    (-60.66063, 0.1, None),
    (39.77479, 5.6, 1.90864),
    (132.04737, 38.642, None),
    (152.54243, 1.0, 1.5343),  # 5
    (13.77192, 3.5, None),
    (-36.28392, 1.0, 1.5204),
    (22.53874, 3.0, 1.90864),
    (-129.54592, 0.7, None),
    (0.0, 76.62, 1.57125),  # 10
    (0.0, 2.9, None),
    (0.0, 27.205, None),
    (72.00194, 1.2, 1.81267),
    (31.11633, 3.8, 1.49926),
    (-40.35496, 2.7, None),  # 15
    (32.46652, 2.2, 1.80822),
    (154.56008, 4.897, None),
    (0.0, 11.0, 1.51872),
    (0.0, 29.0, 1.60718),
    (0.0, 9.245919, None),  # 20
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
out["f_2"] = focal_length(build(ROWS[4:9]))
out["f_3"] = focal_length(build(ROWS[12:17]))
out["f_r"] = focal_length(build(ROWS[4:17]))
print(json.dumps(out))
