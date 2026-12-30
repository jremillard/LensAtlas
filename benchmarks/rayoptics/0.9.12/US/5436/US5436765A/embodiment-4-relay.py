"""Relay lens for a head-mounted display, 6 elements, 15.58 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.78  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (45.528, 1.0, 1.56873),  # 1
    (11.30946, 11.925756, None),
    (42.63346, 12.8883, 1.6727),
    (-36.42143, 0.1, None),
    (242.44093, 1.0, 1.7552),  # 5
    (16.63655, 8.515946, 1.50378),
    (-13.87577, 16.623492, None),
    (38.60163, 18.327962, 1.641),
    (-26.22947, 1.0, 1.80518),
    (204.53911, -0.8376425, None),  # 10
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
out["F_2"] = focal_length(build(ROWS[0:2]))
out["F_1"] = None  # this program cannot calculate it
print(json.dumps(out))
