"""Zoom telescope or binocular with separate dioptre setting, 7.0 to 15.0 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d9, d11, d14
    1: (18.84, 9.09, 12.39, 4.0),
    2: (13.92, 19.85, 6.54, 4.0),
    3: (11.57, 27.87, 0.89, 4.0),
}


def rows(d7, d9, d11, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (67.982, 5.59, 1.51009),  # 1
        (-47.887, 1.8, 1.62364),
        (-161.038, 40.7, None),
        (0.0, 34.0, 1.56883),
        (0.0, 2.0, None),  # 5
        (0.0, 33.0, 1.56883),
        (0.0, d7, None),
        (-26.742, 1.34, 1.51633),
        (22.235, d9, None),
        (41.073, 5.0, 1.713),  # 10
        (-19.675, d11, None),
        (20.784, 5.88, 1.60311),
        (-11.072, 1.3, 1.76182),
        (89.368, d14, None),
        (19.736, 3.0, 1.51633),  # 15
        (-484.218, 10.0, None),  # 16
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
out["f_objective_1"] = focal_length(build(table[0:9]))
out["f_eyepiece_1"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[2])
out["f_objective_2"] = focal_length(build(table[0:9]))
out["f_eyepiece_2"] = focal_length(build(table[9:16]))
table = rows(*POSITIONS[3])
out["f_objective_3"] = focal_length(build(table[0:9]))
out["f_eyepiece_3"] = focal_length(build(table[9:16]))
print(json.dumps(out))
