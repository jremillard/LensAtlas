"""Symmetrical lens of a flat-bed document scanner, 10 elements, 1 : 1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it
DISTANCE = 1014.6639  # of the object

POSITIONS = {  # d4, d21
    1: (6.35, 1014.664),
    2: (23.9522, 1014.663),
}


def rows(d4, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (4837.938, 6.35, 1.64769),  # 1
        (460.9846, 0.0762, None),
        (472.71178, 7.62, 1.62041),
        (-657.606, d4, None),
        (164.4904, 8.89, 1.6516),  # 5
        (493.3188, 5.08, None),
        (125.7046, 15.24, 1.60562),
        (101.4222, 16.383, None),
        (-463.1436, 6.35, 1.53172),
        (463.1436, 3.81, None),  # 10
        (0.0, 3.81, None),
        (-463.1436, 6.35, 1.53172),
        (463.1436, 16.383, None),
        (-101.4222, 15.24, 1.60562),
        (-125.7046, 5.08, None),  # 15
        (-493.3188, 8.89, 1.6516),
        (-164.4904, 6.35, None),
        (657.606, 7.62, 1.62041),
        (-472.71178, 0.0762, None),
        (-460.9846, 6.35, 1.64769),  # 20
        (-4837.938, d21, None),  # 21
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
