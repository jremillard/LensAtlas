"""Projection lens, 10 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.5541, 0.0304, 1.5814),  # 1
    (0.3727, 0.1007, 1.497),
    (4.5188, 0.0017, None),
    (0.3608, 0.0762, 1.7158),
    (1.1565, 0.05, None),  # 5
    (1.2073, 0.0221, 1.49),
    (0.2227, 0.0939, None),
    (0.3839, 0.0312, 1.6396),
    (0.7376, 0.0512, None),
    (-6.8188, 0.0194, 1.6337),  # 10
    (0.3373, 0.1684, None),
    (-0.2671, 0.0249, 1.6727),
    (0.5048, 0.1052, 1.6204),
    (-0.4646, 0.0017, None),
    (1.3871, 0.0893, 1.7132),  # 15
    (-0.5841, 0.1302, None),
    (0.6003, 0.0487, 1.7523),
    (1.3692, 0.083, None),
    (0.0, 0.3322, 1.5163),
    (0.0, 3.87089e-05, None),  # 20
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
out["F2"] = focal_length(build(ROWS[5:11]))
out["F3"] = focal_length(build(ROWS[11:18]))
out["F2S"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
