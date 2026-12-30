"""Macro lens with image stabilizer, magnification 0 to -1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d10, d20
    1: (1e10, 2.5, 42.79006),
    2: (148.95, 42.091, 42.80948),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (58.52, 5.5, 1.7859),  # 1
        (-270.61, 0.2, None),
        (40.87, 4.5, 1.7859),
        (161.56, 2.0, None),
        (-287.15, 1.8, 1.80518),  # 5
        (34.75, 16.0, None),
        (4327.56, 1.8, 1.69895),
        (46.73, 2.0, None),
        (60.05, 4.0, 1.8061),
        (-70.35, d10, None),  # 10
        (194.63, 3.5, 1.80518),
        (-45.84, 1.5, 1.7725),
        (30.78, 4.0, None),
        (-54.38, 1.5, 1.6516),
        (86.55, 2.5, None),  # 15
        (70.87, 4.5, 1.6968),
        (-87.16, 0.2, None),
        (67.07, 1.8, 1.80518),
        (35.41, 6.5, 1.60311),
        (-164.77, d20, None),  # 20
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
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
out["f_group1"] = None  # this program cannot calculate it
out["f_group2a"] = None  # this program cannot calculate it
print(json.dumps(out))
