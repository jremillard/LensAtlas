"""Ultra-high resolution reducing lens, 1/100, f/1.0, 9 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it
DISTANCE = 97.594  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (55.016, 0.286, 1.72151),  # 1
    (-6.132, 0.066, None),
    (4.244, 0.198, 1.51633),
    (1.082, 4.873, None),
    (-3.728, 0.349, 1.63854),  # 5
    (-1.99, 0.193, None),
    (2.203, 0.848, 1.51633),
    (-2.151, 0.078, 1.80518),
    (7.315, 0.102, None),
    (2.189, 0.421, 1.72151),  # 10
    (7.598, 0.015, None),
    (1.555, 0.185, 1.80518),
    (0.849, 0.678, 1.6668),
    (2.906, 0.015, None),
    (1.353, 0.43, 1.7495),  # 15
    (0.905, 0.5233332, None),  # 16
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["m"] = magnification(lens)
out["f_a"] = focal_length(build(ROWS[0:4]))
out["f_b"] = focal_length(build(ROWS[4:16]))
print(json.dumps(out))
