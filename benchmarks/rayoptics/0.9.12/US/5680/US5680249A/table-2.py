"""Zoom lens with relay for an electronic camera, 14 elements, 4.7 to 6.0 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24  # not given in the patent
EPD = 0.24  # no value depends on it

POSITIONS = {  # d8, d16, d29
    1: (23.89, 32.09, 0.1708448),
    2: (12.5, 36.27, 0.1710082),
}


def rows(d8, d16, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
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
        (-39.5, 68.0, None),
        (12.947, 1.35, 1.6968),
        (34.52, 0.2, None),  # 20
        (5.806, 2.63, 1.804),
        (86.026, 0.8, None),
        (-22.27, 0.7, 1.80518),
        (3.537, 1.01, None),
        (-36.775, 1.0, 1.5927),  # 25
        (5.044, 3.38, 1.883),
        (-9.531, 4.38, None),
        (0.0, 4.91, 1.51633),
        (0.0, d29, None),  # 29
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
out["f_relay"] = focal_length(build(table[18:27]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:16]))
print(json.dumps(out))
