"""Zoom relay lens for a display worn on the head, 1.0 and 0.5 times, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 0.665  # of the object

POSITIONS = {  # d2, d10, d18, d20
    1: (20.13, 7.33, 20.13, 0.6650518),
    2: (33.29, 0.76, 13.55, 0.6631078),
}


def rows(d2, d10, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (0.0, 1.92, 1.60311),  # 1
        (-28.949, d2, None),
        (-5.368, 2.4, 1.64769),
        (-6.268, 0.1, None),
        (7.847, 1.96, 1.7725),  # 5
        (-21.342, 0.16, None),
        (-15.623, 0.67, 1.64769),
        (5.669, 0.44, None),
        (8.438, 0.95, 1.7725),
        (14.849, d10, None),  # 10
        (-14.849, 0.95, 1.7725),
        (-8.438, 0.44, None),
        (-5.669, 0.67, 1.64769),
        (15.623, 0.16, None),
        (21.342, 1.96, 1.7725),  # 15
        (-7.847, 0.1, None),
        (6.268, 2.4, 1.64769),
        (5.368, d18, None),
        (28.949, 1.92, 1.60311),
        (0.0, d20, None),  # 20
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table, distance=DISTANCE)
out["magnification_1"] = magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
