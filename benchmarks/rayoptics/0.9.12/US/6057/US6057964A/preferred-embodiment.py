"""Zoom lens for a laser projector, 15 elements, angles times 0.57 to 1.52. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d19
    1: (96.7, 5.9),
    2: (65.4, 10.2),
    3: (43.0, 15.6),
    4: (24.8, 23.4),
    5: (12.2, 33.0),
}


def rows(d13, d19):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (101.0, 4.0, 1.7343),  # 1
        (35.0, 10.0, 1.6225),
        (-94.0, 0.5, None),
        (44.0, 6.0, 1.6225),
        (112.0, 0.5, None),  # 5
        (24.0, 10.0, 1.6225),
        (55.0, 3.0, 1.5343),
        (14.0, 22.0, None),
        (0.0, 42.0, None),
        (44.0, 5.0, 1.5421),  # 10
        (-88.0, 15.0, None),
        (62.0, 2.0, 1.5848),
        (24.0, d13, None),
        (54.0, 10.0, 1.5187),
        (-20.0, 2.0, 1.7923),  # 15
        (-55.0, 8.0, None),
        (87.0, 2.0, 1.5848),
        (16.0, 10.0, 1.5544),
        (-40.0, d19, None),
        (-280.0, 8.0, 1.7617),  # 20
        (-28.0, 2.0, 1.5187),
        (18.0, 15.0, None),
        (-17.0, 3.0, 1.7923),
        (-37.0, 0.5, None),
        (137.0, 5.0, 1.6539),  # 25
        (-80.0, 0.0, None),  # 26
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
out["f_first"] = focal_length(build(table[0:8]))
out["f_second_1"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[2])
out["f_second_2"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[3])
out["f_second_3"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[4])
out["f_second_4"] = focal_length(build(table[9:26]))
table = rows(*POSITIONS[5])
out["f_second_5"] = focal_length(build(table[9:26]))
print(json.dumps(out))
