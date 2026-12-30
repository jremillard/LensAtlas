"""Lens for measuring light directions, 4.816 mm, up to 80.2 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.24  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-7.282, 5.655, 1.8467),  # 1
    (-8.416, 0.2, None),
    (-16.951, 4.653, 1.7995),
    (-13.783, 0.2, None),
    (-61.743, 4.252, 1.834),  # 5
    (-28.714, 0.2, None),
    (104.609, 4.19, 1.834),
    (-119.381, 19.86, None),
    (28.318, 10.0, 1.7815),
    (20.188, 21.649, None),  # 10
    (130.935, 5.577, 1.8467),
    (-70.705, 112.231, None),
    (0.0, 10.68, None),
    (317.745, 4.152, 1.7292),
    (-21.008, 1.0, 1.8467),  # 15
    (-62.094, 0.2, None),
    (31.571, 2.687, 1.755),
    (133.574, 25.0, None),
    (0.0, 15.029, None),  # 19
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
out["f1"] = focal_length(build(ROWS[0:8]))
out["fB1"] = None  # this program cannot calculate it
out["fB"] = None  # this program cannot calculate it
print(json.dumps(out))
