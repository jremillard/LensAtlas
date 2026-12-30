"""Lens for measuring light directions, 4.86 mm, up to 80.9 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-6.517, 6.814, 1.8467),  # 1
    (-8.251, 0.2, None),
    (-22.577, 4.522, 1.7995),
    (-15.16, 0.2, None),
    (-334.497, 4.137, 1.834),  # 5
    (-38.094, 40.0, None),
    (52.724, 5.68, 1.834),
    (348.608, 8.715, None),
    (42.136, 10.0, 1.788),
    (20.459, 8.237, None),  # 10
    (32.593, 10.0, 1.8467),
    (98.88, 102.751, None),
    (0.0, 3.403, None),
    (293.946, 3.203, 1.7292),
    (-19.202, 1.0, 1.8467),  # 15
    (-53.888, 0.2, None),
    (29.223, 1.948, 1.755),
    (89.68, 25.0, None),
    (0.0, 14.87, None),  # 19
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
out["f1"] = focal_length(build(ROWS[0:6]))
out["fB1"] = None  # this program cannot calculate it
print(json.dumps(out))
