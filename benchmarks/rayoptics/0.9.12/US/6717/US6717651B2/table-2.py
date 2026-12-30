"""Lithography lens, 28 elements, magnification -0.4, NA 0.3, 248 nm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 100.54099  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 23.49989, 1.508389),  # 1
    (327.21806, 16.60623, None),
    (745.99255, 24.29147, 1.508389),
    (-792.674, 1.0, None),
    (477.75742, 25.30887, 1.508389),  # 5
    (-1067.61, 1.0, None),
    (397.56382, 26.07925, 1.508389),
    (-1506.228, 1.0, None),
    (308.67554, 27.77416, 1.508389),
    (-1711.865, 1.0, None),  # 10
    (255.43901, 19.44571, 1.508389),
    (134.49939, 21.21029, None),
    (392.48722, 17.71194, 1.508389),
    (166.81409, 21.72514, None),
    (2316.17366, 17.02197, 1.508389),  # 15
    (257.8257, 58.8623, None),
    (-127.30481, 18.70569, 1.508389),
    (-2339.587, 12.42892, None),
    (-327.18173, 20.59271, 1.508389),
    (-620.90663, 37.00065, None),  # 20
    (-1533.812, 30.36053, 1.508389),
    (-212.87813, 1.0, None),
    (1152.5161, 29.21679, 1.508389),
    (-347.7722, 1.0, None),
    (366.50812, 29.12826, 1.508389),  # 25
    (-816.19208, 1.0, None),
    (289.18973, 25.66665, 1.508389),
    (-3215.237, 1.02318, None),
    (221.16412, 29.15903, 1.508389),
    (362.33564, 13.1969, None),  # 30
    (-1429.498, 16.90899, 1.508389),
    (128.70362, 25.44667, None),
    (-171.4058, 13.89425, 1.508389),
    (241.11901, 49.13964, None),
    (-150.49549, 16.5889, 1.508389),  # 35
    (-4555.026, 13.58757, None),
    (-254.20194, 24.13589, 1.508389),
    (-200.61407, 1.0, None),
    (-3182.497, 22.23957, 1.508389),
    (-292.36148, 1.0, None),  # 40
    (2596.3187, 32.65875, 1.508389),
    (-225.72431, 1.0, None),
    (228.47592, 37.12921, 1.508389),
    (-1062.273, 10.36255, None),
    (-480.45072, 24.00219, 1.508389),  # 45
    (-3004.945, 1.0, None),
    (269.60675, 22.95075, 1.508389),
    (773.94795, 1.0, None),
    (318.85934, 22.48602, 1.508389),
    (462.73199, 74.40343, None),  # 50
    (-786.03086, 16.99427, 1.508389),
    (-365.94219, 52.49696, None),
    (-149.65954, 12.21313, 1.508389),
    (459.79301, 5.32364, None),
    (99.59299, 18.48013, 1.508389),  # 55
    (794.31006, 30.0, None),  # 56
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
