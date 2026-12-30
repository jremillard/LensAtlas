"""Lithography lens with a concave mirror, 193 nm, NA 0.5, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 29  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 2.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (45.63, 10.0, 1.561),  # 1
    (-183.72, 12.0, None),
    (-91.37, 6.0, 1.561),
    (47.38, 11.7, None),
    (-221.1, 10.0, 1.561),  # 5
    (-98.95, 7.3, None),
    (-110.83, 6.0, 1.561),
    (66.11, 3.0, None),
    (0.0, 40.0, 1.561),
    (0.0, 77.7, None),  # 10
    (-78.96, 7.2, 1.561),
    (-145.84, 4.3, None),
    (-92.7, -4.3, "mirror"),
    (-145.84, -7.2, 1.561),
    (-78.96, -77.7, None),  # 15
    (0.0, -40.0, 1.561),
    (0.0, -4.0, None),
    (40.58, -6.0, 1.561),
    (36.69, -1.0, None),
    (-212.61, -10.0, 1.561),  # 20
    (65.47, -1.0, None),
    (134.41, -6.0, 1.561),
    (75.11, -1.0, None),
    (-319.62, -9.4, 1.561),
    (119.09, -32.9, None),  # 25
    (-56.25, -6.0, 1.561),
    (120.67, -1.0, None),
    (-49.04, -6.0, 1.561),
    (-99.71, -4.0, None),
    (48.5, -5.6, 1.561),  # 30
    (-54.15, -4.3, None),
    (361.48, -8.2, 1.561),
    (76.92, -0.3, None),
    (-145.52, -8.2, 1.561),
    (71.54, -3.7, None),  # 35
    (37.19, -6.7, 1.561),
    (41.33, -1.0, None),
    (-194.05, -8.0, 1.561),
    (62.51, -1.0, None),
    (-17.77, -5.7, 1.561),  # 40
    (-13.88, -2.5, None),
    (-17.52, -8.0, 1.561),
    (-93.95, -0.5, None),
    (-98.19, -3.7, 1.561),
    (-31.3, -7.139444, None),  # 45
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
