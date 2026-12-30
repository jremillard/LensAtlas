"""Laser recording system with collimator, relay lenses and objective, 780 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 780.0  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 4.861  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (-7.871, 1.9, 1.86888),  # 1
    (-6.23, 1.97, None),
    (16.83, 1.9, 1.61139),
    (-7.241, 1.2, 1.82484),
    (-15.563, 6.28, None),  # 5
    (36.25, 1.3, 1.82484),
    (14.372, 0.45, None),
    (116.842, 1.6, 1.72007),
    (-17.35, 4.0, None),
    (0.0, 6.0, 1.51072),  # 10
    (0.0, 5.028, None),
    (34.0, 2.0, 1.68468),
    (-24.5, 1.5, 1.78565),
    (-180.77, 94.841, None),
    (180.77, 1.5, 1.78565),  # 15
    (24.5, 2.0, 1.68468),
    (-34.0, 38.075, None),
    (0.0, 56.0, 1.51072),
    (0.0, 10.0, None),
    (7.056, 1.17, 1.76203),  # 20
    (-80.922, 0.43, None),
    (-6.667, 0.8, 1.82484),
    (4.194, 1.42, 1.76203),
    (-65.76, 0.78, None),
    (16.72, 1.22, 1.76203),  # 25
    (-8.327, 0.05, None),
    (3.3, 1.15, 1.76203),
    (6.818, 1.783, None),
    (0.0, 1.2, 1.51072),
    (0.0, -0.0004239233, None),  # 30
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
lens = build(ROWS, distance=DISTANCE)
out["m"] = abs(magnification(lens))
print(json.dumps(out))
