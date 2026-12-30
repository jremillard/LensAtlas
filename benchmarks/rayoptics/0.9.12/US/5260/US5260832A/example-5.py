"""Lithography lens for 365 nm, NA 0.55, example 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 365.0  # nm
STOP = 28  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-160.871, 12.5, 1.53577),  # 1
    (-3042.237, 37.543, 1.68816),
    (-276.972, 1.25, None),
    (924.249, 26.108, 1.70826),
    (-517.336, 1.25, None),  # 5
    (360.906, 27.247, 1.70826),
    (-1284.981, 1.25, None),
    (291.736, 51.175, 1.64177),
    (-123.66, 22.935, 1.64035),
    (75.015, 31.102, None),  # 10
    (-136.141, 12.5, 1.53577),
    (198.932, 1.25, None),
    (156.713, 75.896, 1.69377),
    (-135.199, 4.396, None),
    (-108.356, 12.5, 1.55881),  # 15
    (174.685, 33.885, None),
    (-80.542, 12.5, 1.6664),
    (1057.599, 43.876, 1.53577),
    (-136.636, 1.25, None),
    (-350.875, 26.069, 1.65599),  # 20
    (-195.286, 1.25, None),
    (1984.422, 38.999, 1.60189),
    (-258.154, 1.25, None),
    (361.244, 34.469, 1.67717),
    (-1057.393, 1.25, None),  # 25
    (196.491, 35.213, 1.60763),
    (1206.64, 1.25, None),
    (137.471, 54.194, 1.53577),
    (-609.635, 12.5, 1.67508),
    (90.424, 18.571, None),  # 30
    (11044.575, 12.5, 1.6664),
    (98.328, 12.241, None),
    (592.755, 17.335, 1.70826),
    (-435.824, 1.25, None),
    (95.932, 73.213, 1.6293),  # 35
    (124.19, 1.25, None),
    (58.297, 21.991, 1.57066),
    (0.0, 15.0, None),  # 38
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
