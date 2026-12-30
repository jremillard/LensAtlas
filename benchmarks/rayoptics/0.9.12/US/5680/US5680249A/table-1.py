"""Zoom lens with relay for an electronic camera, 15 elements, 4.9 to 6.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d8, d16, d31
    1: (23.89, 32.09, 0.005485465),
    2: (12.5, 36.27, 0.005659351),
}


def rows(d8, d16, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, index."""
    return [
        (206.849, 3.07, 1.51633),  # 1
        (-206.849, 0.1, None),
        (112.397, 1.5, 1.8061),
        (17.827, 6.44, None),
        (435.054, 1.4, 1.6968),  # 5
        (36.456, 0.7, None),
        (25.758, 4.5, 1.80518),
        (116.421, d8, None),
        (58.125, 2.57, 1.70154),
        (-58.125, 1.46, None),  # 10
        (15.35, 2.79, 1.6968),
        (58.481, 0.55, None),
        (-123.305, 5.5, 1.80518),
        (14.523, 5.54, None),
        (256.227, 2.8, 1.71299),  # 15
        (-23.537, d16, None),
        (39.5, 11.5, 1.51633),
        (-39.5, 66.0, None),
        (11.306, 1.65, 1.6968),
        (1800.0, 0.2, None),  # 20
        (5.637, 2.03, 1.6968),
        (31.12, 0.8, None),
        (134.792, 1.05, 1.80518),
        (3.6, 2.13, None),
        (-5.0, 1.0, 1.5927),  # 25
        (36.169, 2.09, 1.883),
        (-8.327, 0.2, None),
        (12.107, 1.53, 1.804),
        (-102.957, 3.2, None),
        (0.0, 4.91, 1.51633),  # 30
        (0.0, d31, None),  # 31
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
table = rows(*POSITIONS[1])
out["f_objective_1"] = focal_length(build(table[0:16]))
out["f_condenser"] = focal_length(build(table[16:18]))
out["f_relay"] = focal_length(build(table[18:29]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:16]))
print(json.dumps(out))
