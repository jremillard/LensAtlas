"""Projection lens, 5 elements, 1 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.3007, 0.0932, 1.6204),  # 1
    (0.6069, 0.1576, None),
    (0.4082, 0.0789, 1.6204),
    (5.2038, 0.0639, None),
    (-0.2777, 0.0201, 1.8052),  # 5
    (0.4321, 0.1421, None),
    (-0.7541, 0.1059, 1.67),
    (-0.4968, 0.0023, None),
    (0.8614, 0.0746, 1.7015),
    (-0.8225, 0.054, None),  # 10
    (0.0, 0.3556, 1.5163),
    (0.0, 0.1474365, None),  # 12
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
out["F12"] = focal_length(build(ROWS[0:4]))
radius, thickness, index = ROWS[4]
out["F3"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)]))
radius, thickness, index = ROWS[8]
out["F5"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)]))
print(json.dumps(out))
