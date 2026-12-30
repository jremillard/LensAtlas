"""Reproduction lens, 8 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (43.292, 9.005, 1.658),  # 1
    (133.279, 1.334, None),
    (28.255, 8.271, 1.678),
    (52.603, 2.535, 1.783),
    (18.831, 6.337, None),  # 5
    (46.768, 3.202, 1.511),
    (71.905, 8.538, None),
    (-62.782, 3.202, 1.511),
    (-54.248, 6.337, None),
    (-19.576, 2.535, 1.74),  # 10
    (-39.883, 7.671, 1.623),
    (-23.1, 0.667, None),
    (-163.534, 5.069, 1.694),
    (-60.1, 56.19758, None),  # 14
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
out["f3"] = focal_length(build(ROWS[5:7]))
out["f4"] = focal_length(build(ROWS[7:9]))
print(json.dumps(out))
