"""Lithography lens with a mirror, 193 nm, NA 0.7, table 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.3  # nm
STOP = 53
EPD = 1.0  # no value depends on it
DISTANCE = 35.0  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (396.818, 16.0, 1.560326),  # 1
    (-411120.0, 1.0, None),
    (0.0, 85.5, 1.560326),
    (0.0, 435.933, None),
    (559.897, 35.0, 1.560326),  # 5
    (-763.942, 2.707, None),
    (-627.112, 15.0, 1.560326),
    (2056.9, 24.065, None),
    (-323.749, 15.0, 1.560326),
    (-4114.5, 41.268, None),  # 10
    (-197.452, 15.0, 1.560326),
    (-416.693, 13.024, None),
    (-278.696, -13.024, "mirror"),
    (-416.693, -15.0, 1.560326),
    (-197.452, -41.268, None),  # 15
    (-4114.5, -15.0, 1.560326),
    (-323.749, -24.065, None),
    (2056.9, -15.0, 1.560326),
    (-627.112, -2.707, None),
    (-763.942, -35.0, 1.560326),  # 20
    (559.897, -420.933, None),
    (0.0, 84.857, "mirror"),
    (391.689, 35.0, 1.560326),
    (-391.139, 54.674, None),
    (-217.12, 15.0, 1.560326),  # 25
    (328.292, 6.584, None),
    (363.974, 48.0, 1.560326),
    (-352.092, 11.973, None),
    (753.003, 34.0, 1.560326),
    (-915.634, 62.045, None),  # 30
    (369.054, 20.0, 1.560326),
    (218.165, 56.274, None),
    (-247.872, 17.0, 1.560326),
    (-420.231, 1.0, None),
    (970.166, 40.0, 1.560326),  # 35
    (-383.655, 110.429, None),
    (556.298, 30.0, 1.560326),
    (-5145.2, 1.0, None),
    (275.093, 22.0, 1.560326),
    (186.724, 57.861, None),  # 40
    (-249.939, 24.499, 1.560326),
    (-573.695, 138.278, None),
    (-424.514, 35.114, 1.560326),
    (-274.834, 1.0, None),
    (391.263, 17.0, 1.560326),  # 45
    (226.128, 16.728, None),
    (383.272, 43.0, 1.560326),
    (-863.203, 1.0, None),
    (239.284, 18.5, 1.560326),
    (178.197, 11.299, None),  # 50
    (237.727, 34.0, 1.560326),
    (1618.0, 10.0, None),
    (0.0, 0.0, None),
    (165.688, 34.0, 1.560326),
    (445.266, 9.217, None),  # 55
    (1247.9, 22.0, 1.501436),
    (-503.423, 0.1, None),
    (-771.731, 12.0, 1.560326),
    (131.678, 0.1, None),
    (124.872, 29.133, 1.560326),  # 60
    (115.885, 13.283, None),
    (179.986, 35.0, 1.560326),
    (-802.711, 0.1, None),
    (110.497, 77.422, 1.501436),
    (2393.5, 0.1, None),  # 65
    (234.953, 25.804, 1.501436),
    (-500.0, 15.0, None),  # 67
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
