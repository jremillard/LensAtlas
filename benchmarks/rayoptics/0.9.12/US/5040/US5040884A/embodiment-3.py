"""Reproduction lens, 7 elements, 43 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (18.114, 6.904, 1.816),  # 1
    (80.068, 1.81, 1.84666),
    (31.795, 0.5, None),
    (12.438, 1.978, 1.84666),
    (9.375, 3.988, None),  # 5
    (0.0, 6.168, None),
    (-8.351, 1.589, 1.84666),
    (-10.423, 0.5, None),
    (-67.589, 2.394, 1.84666),
    (317.465, 5.794, 1.816),  # 10
    (-19.657, 27.708, None),
    (0.0, 0.7, 1.51633),
    (0.0, 1.277198, None),  # 13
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
out["f12"] = focal_length(build(ROWS[0:3]))
print(json.dumps(out))
