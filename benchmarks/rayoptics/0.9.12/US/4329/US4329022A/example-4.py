"""Zoom lens, 10 elements, 100 to 198 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d20
    1: (117.3, 142.219816),
    2: (50.48, 176.744309),
    3: (4.07, 224.126388),
}


def rows(d10, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (611.5508, 19.03, 1.6668),  # 1
        (-3225.81, 0.37, None),
        (685.484, 8.57, 1.72342),
        (83.8133, 51.13, None),
        (16791.25, 14.9, 1.60323),  # 5
        (-233.2258, 1.13, None),
        (-255.605, 6.69, 1.7725),
        (148.456, 4.03, None),
        (127.806, 19.56, 1.6727),
        (-4849.38, d10, None),  # 10
        (195.685, 11.98, 1.63854),
        (-728.024, 7.71, None),
        (98.956, 15.43, 1.51633),
        (348.297, 0.39, None),
        (94.968, 20.16, 1.51633),  # 15
        (189.552, 7.02, None),
        (-866.323, 15.1, 1.80518),
        (69.419, 9.07, None),
        (193.996, 21.37, 1.60323),
        (-139.032, d20, None),  # 20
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
