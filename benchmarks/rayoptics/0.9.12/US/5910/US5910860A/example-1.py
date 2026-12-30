"""Zoom lens, 10 elements, 6 to 12 mm, f/2.8 to 3.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.3  # no value depends on it

POSITIONS = {  # d8, d9, d19, d21
    1: (12.48, 6.25, 1.34, 0.01291888),
    2: (5.33, 4.44, 3.15, 0.01459962),
    3: (1.6, 1.9, 5.69, 0.01023519),
}


def rows(d8, d9, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (15.291, 4.17, 1.48749),  # 1
        (-180.022, 0.5, None),
        (45.628, 1.0, 1.83481),
        (5.94, 2.47, None),
        (-30.638, 0.9, 1.816),  # 5
        (61.24, 0.54, None),
        (11.876, 2.15, 1.84666),
        (31.598, d8, None),
        (0.0, d9, None),
        (11.377, 2.24, 1.804),  # 10
        (-23.698, 0.1, None),
        (8.29, 1.99, 1.618),
        (125.277, 0.29, None),
        (-18.481, 0.9, 1.80518),
        (12.032, 2.17, None),  # 15
        (12.115, 0.9, 1.84666),
        (5.172, 2.15, None),
        (9.866, 2.46, 1.804),
        (-25.016, d19, None),
        (0.0, 5.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
out["fg1"] = focal_length(build(table[0:8]))
out["fg2"] = focal_length(build(table[9:19]))
out["fe1"] = focal_length(build(table[0:2]))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["ex_1"] = None  # this program cannot calculate it
out["ex_2"] = None  # this program cannot calculate it
out["ex_3"] = None  # this program cannot calculate it
print(json.dumps(out))
