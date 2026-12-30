"""Zoom lens, 13 elements, 73.7 to 197.44 mm, f/2.9 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d11, d23
    1: (4.17, 36.92, 37.80296),
    2: (11.92, 15.79, 49.2146),
    3: (15.42, 0.5, 59.69907),
}


def rows(d5, d11, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (57.608, 3.0, 1.805),  # 1
        (39.733, 11.7, 1.487),
        (-191.098, 0.1, None),
        (64.318, 4.6, 1.487),
        (361.085, d5, None),  # 5
        (-477.713, 2.5, 1.785),
        (-135.642, 1.8, 1.773),
        (38.56, 5.9, None),
        (-42.385, 2.0, 1.64),
        (38.063, 5.3, 1.785),  # 10
        (351.153, d11, None),
        (124.387, 3.9, 1.487),
        (-142.452, 0.1, None),
        (68.977, 3.9, 1.487),
        (0.0, 0.1, None),  # 15
        (53.977, 8.3, 1.487),
        (-50.419, 1.8, 1.785),
        (-3696.262, 17.96, None),
        (0.0, 1.426, None),
        (388.069, 12.932, 1.648),  # 20
        (-61.324, 18.143, None),
        (-26.2, 1.5, 1.806),
        (-63.333, d23, None),  # 23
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
