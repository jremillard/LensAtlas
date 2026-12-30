"""Macro telephoto lens, 8 elements, 92.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 266.29896  # of the object

POSITIONS = {  # d6, d11, d14
    1: (23.4562, 8.0482, 84.36332),
}


def rows(d6, d11, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (75.061, 4.0, 1.618),  # 1
        (-59.869, 2.054, None),
        (-50.082, 1.4, 1.76182),
        (-285.675, 0.25, None),
        (68.51, 3.0, 1.618),  # 5
        (-185.718, d6, None),
        (-52.534, 1.25, 1.49388),
        (51.928, 1.868, None),
        (-69.542, 2.25, 1.80518),
        (-23.953, 1.25, 1.60311),  # 10
        (60.351, d11, None),
        (184.454, 1.25, 1.80518),
        (31.489, 5.0, 1.7725),
        (-49.163, d14, None),  # 14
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
out["m_1"] = magnification(lens)
print(json.dumps(out))
