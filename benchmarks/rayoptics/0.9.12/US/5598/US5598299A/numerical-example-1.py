"""Macro lens with image stabilizer, magnification 0 to -1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d23
    1: (1e10, 2.5, 42.20427),
    2: (148.58, 42.176, 42.15677),
}


def rows(d13, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (68.45, 4.5, 1.6968),  # 1
        (-656.97, 0.2, None),
        (37.35, 3.5, 1.7859),
        (70.62, 0.3, None),
        (39.68, 3.5, 1.7859),  # 5
        (67.52, 1.2, None),
        (121.84, 1.8, 1.80518),
        (24.87, 16.0, None),
        (-34.06, 1.8, 1.69895),
        (-78.7, 3.5, 1.8061),  # 10
        (-39.02, 0.2, None),
        (351.98, 2.5, 1.7859),
        (-98.37, d13, None),
        (-1272.56, 3.5, 1.80518),
        (-29.07, 1.5, 1.7725),  # 15
        (34.98, 3.5, None),
        (-77.45, 1.5, 1.6516),
        (77.58, 2.5, None),
        (66.06, 4.5, 1.6968),
        (-91.9, 0.2, None),  # 20
        (66.51, 1.8, 1.80518),
        (31.53, 6.5, 1.60311),
        (-199.11, d23, None),  # 23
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
