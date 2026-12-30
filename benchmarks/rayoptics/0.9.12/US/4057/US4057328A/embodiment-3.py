"""Reproduction lens, 8 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (42.24, 9.628, 1.658),  # 1
    (86.542, 1.328, None),
    (29.19, 7.835, 1.651),
    (45.43, 0.332, None),
    (30.932, 2.656, 1.807),  # 5
    (17.784, 7.304, None),
    (63.751, 3.187, 1.498),
    (87.125, 8.765, None),
    (-75.216, 3.187, 1.498),
    (-68.547, 6.64, None),  # 10
    (-18.527, 2.656, 1.755),
    (-33.967, 7.038, 1.67),
    (-23.101, 1.328, None),
    (-103.892, 5.312, 1.678),
    (-43.949, 57.75574, None),  # 15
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
out["f3"] = focal_length(build(ROWS[6:8]))
out["f4"] = focal_length(build(ROWS[8:10]))
print(json.dumps(out))
