"""Camera lens for measuring shapes, 25 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-50.9, 5.0, 1.487),  # 1
    (52.28, 7.31, None),
    (97.15, 10.0, 1.745),
    (-57.8, 16.01, None),
    (15.84, 5.08, 1.653),  # 5
    (28.77, 0.78, None),
    (16.64, 2.14, 1.755),
    (8.11, 5.0, None),
    (14.65, 4.27, 1.755),
    (10.77, 6.37, None),  # 10
    (-15.52, 5.72, 1.542),
    (-10.68, 1.0, None),
    (0.0, 21.86, None),
    (62.16, 3.3, 1.487),
    (-39.64, 1.99, None),  # 15
    (29.17, 4.1, 1.487),
    (759.66, 17.29, None),
    (0.0, 1.05, 1.507),
    (0.0, 1.11, None),  # 19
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
out["fA"] = focal_length(build(ROWS[0:2]))
out["fB"] = focal_length(build(ROWS[2:4]))
out["pupil"] = None  # this program cannot calculate it
print(json.dumps(out))
