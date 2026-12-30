"""Compact zoom lens for 35 mm film, f = 26.06 to 49.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7
    1: (1.06,),
    2: (3.25,),
    3: (5.68,),
}


def rows(d7):
    """Surfaces 1 to 9: radius (0 is flat), thickness, index."""
    return [
        (10.73, 1.5, 1.59127),  # 1
        (16.62, 1.36, None),
        (0.0, 0.93, None),
        (-68.99, 1.73, 1.55083),
        (19.86, 1.14, None),  # 5
        (31.71, 7.0, 1.77567),
        (-12.07, d7, None),
        (-9.91, 2.48, 1.57828),
        (1000.0, 36.82544, None),  # 9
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
lens = build(table)
out["f_1"] = focal_length(lens)
out["front_f"] = focal_length(build(table[0:7]))
out["rear_f"] = focal_length(build(table[7:9]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["front_bf"] = None  # this program cannot calculate it
print(json.dumps(out))
