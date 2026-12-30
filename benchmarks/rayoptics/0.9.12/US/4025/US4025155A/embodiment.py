"""Rigid endoscope with five relay lenses and eyepiece, objective 1.155 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.5, 1.8061),  # 1
    (0.733, 0.5, None),
    (0.0, 2.6, 1.7859),
    (0.0, 0.83, 1.8061),
    (-1.842, 0.2, None),  # 5
    (-14.765, 1.45, 1.67),
    (-1.018, 0.36, 1.7847),
    (-2.831, 1.16, None),
    (3.856, 6.0, 1.5163),
    (-3.856, 1.3, None),  # 10
    (0.0, 24.0, 1.5163),
    (0.0, 1.0, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),  # 15
    (0.0, 24.0, 1.5163),
    (0.0, 1.05, None),
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (0.0, 24.0, 1.5163),  # 20
    (0.0, 1.39, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (0.0, 24.0, 1.5163),  # 25
    (0.0, 1.05, None),
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (0.0, 24.0, 1.5163),
    (0.0, 1.39, None),  # 30
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (0.0, 24.0, 1.5163),
    (0.0, 1.05, None),  # 35
    (10.105, 6.0, 1.5163),
    (-10.105, 1.4, None),
    (0.0, 24.0, 1.5163),
    (0.0, 1.39, None),
    (8.084, 1.0, 1.6989),  # 40
    (3.399, 3.0, 1.589),
    (-13.78, 1.0, None),
    (0.0, 24.0, 1.5163),
    (0.0, 1.05, None),
    (10.105, 6.0, 1.5163),  # 45
    (-10.105, 1.4, None),
    (0.0, 24.0, 1.5163),
    (0.0, 1.39, None),
    (8.084, 1.0, 1.6989),
    (3.399, 3.0, 1.589),  # 50
    (-13.78, 1.0, None),
    (0.0, 16.18, 1.5163),
    (0.0, 3.58, None),
    (-67.722, 1.0, 1.51633),
    (12.798, 15.33, None),  # 55
    (8.701, 0.8, 1.78472),
    (4.339, 2.6, 1.58904),
    (-12.162, 0.0, None),  # 58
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
out["f_a"] = focal_length(build(ROWS[0:53]))
out["f_b"] = focal_length(build(ROWS[53:58]))
print(json.dumps(out))
