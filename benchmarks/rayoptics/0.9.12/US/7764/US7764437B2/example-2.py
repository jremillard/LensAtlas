"""Magnifying endoscope objective, 10 elements. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d5, d7, d8, d10, d15, d18
    1: (10.8102, 0.7889, 0.1888, 0.1134, 1.0071, 0.5262, 0.6804),
    2: (3.02383, 0.4292, 0.5485, 0.8137, 0.3068, 0.5262, 0.6804),
    3: (1.6253, 0.4292, 0.5485, 0.8137, 0.3068, 0.0782, 1.1284),
}


def rows(d5, d7, d8, d10, d15, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3024, 1.883),  # 1
        (0.7806, 1.0011, None),
        (-4.0791, 0.2646, 1.883),
        (0.9499, 0.7257, 1.53172),
        (-1.1705, d5, None),  # 5
        (4.5575, 0.4914, 1.48749),
        (-1.4772, d7, None),
        (0.0, d8, None),
        (0.0, 0.2268, 1.883),
        (1.7636, d10, None),  # 10
        (1.7477, 0.756, 1.43875),
        (-2.4155, 0.0756, None),
        (2.8472, 0.8996, 1.6727),
        (-1.028, 0.2646, 1.883),
        (2.1495, d15, None),  # 15
        (1.6657, 0.9903, 1.603),
        (-1.666, 0.2646, 1.84666),
        (0.0, d18, None),
        (0.0, 2.1167, 1.5592),
        (0.0, 0.0378, None),  # 20
        (0.0, 0.2268, 1.51633),
        (0.0, 0.0, None),  # 22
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_3"] = magnification(lens)
print(json.dumps(out))
