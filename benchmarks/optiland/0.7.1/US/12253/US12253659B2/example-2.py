"""Wide projection zoom with an intermediate image, 4.14 to 4.43 mm, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 41
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d53, d57
    1: (62.693, 2.0067, 3.8696, 12.7, 1.01173),
    2: (55.7106, 8.989, 3.4418, 13.1277, 1.02018),
    3: (47.0668, 17.6328, 2.8476, 13.722, 1.02352),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -9.46159e-06, -5.93665e-08, 2.59365e-11, 0.0, 0.0),
    8: (-0.829046, -2.04827e-05, -1.44054e-07, -2.39467e-10, 1.4829e-12, 0.0),
    19: (0.0, 1.63319e-05, -1.25916e-07, 2.56894e-10, -8.18906e-13, 2.03635e-15),
    20: (0.0, 2.92131e-05, -2.07775e-08, -1.05659e-10, 3.782e-13, -2.31438e-17),
    29: (0.0, 6.25077e-05, -1.55377e-07, 8.1559e-11, 0.0, 0.0),
    30: (0.0, 3.16767e-06, -1.0987e-07, 3.77124e-11, 0.0, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d53, d57):
    """Surfaces 1 to 57: radius, thickness, index."""
    return [
        (77.7481, 4.5, 1.90366),  # 1
        (45.0253, 13.8947, None),
        (95.0798, 7.4633, 1.72342),
        (255.2096, 1.2, None),
        (71.3664, 2.5, 1.8042),  # 5
        (21.0078, 4.5204, None),
        (23.3916, 3.2, 1.80998),
        (11.5509, 8.1034, None),
        (26.8893, 4.9696, 1.8061),
        (272.9029, 1.3322, None),  # 10
        (-77.5489, 17.1147, 1.618),
        (-42.2746, 0.2, None),
        (35.1817, 6.0553, 1.497),
        (-43.0042, 1.7879, None),
        (-24.9952, 1.0, 1.86966),  # 15
        (109.984, 1.0655, None),
        (-472.8379, 8.4718, 1.497),
        (-19.6504, 0.2, None),
        (-37.2699, 5.2071, 1.68948),
        (-25.0, 3.4993, None),  # 20
        (63.0322, 13.3298, 1.497),
        (-75.4043, 0.2, None),
        (81.0864, 7.3461, 1.92286),
        (-873.636, 0.2, None),
        (27.9611, 8.5507, 1.92286),  # 25
        (46.1815, 12.9305, None),
        (-58.5425, 3.4851, 1.80809),
        (31.4285, 5.022, None),
        (500.0, 3.0, 1.68948),
        (21.8491, 30.5794, None),  # 30
        (-112.497, 12.2085, 1.83481),
        (-39.7121, d32, None),
        (179.5005, 5.6798, 1.8061),
        (-200.273, 43.1871, None),
        (-40.1742, 1.5, 1.738),  # 35
        (69.2151, 2.8832, None),
        (88.1055, 7.7618, 1.55032),
        (-33.8869, d38, None),
        (26.2934, 4.9663, 1.5927),
        (61.8278, 1.928, None),  # 40
        (INF, 0.2584, None),
        (25.6667, 1.5, 1.56883),
        (17.773, 27.7587, None),
        (-24.2906, 1.0, 1.738),
        (591.0732, 0.2, None),  # 45
        (129.0977, 6.8316, 1.437),
        (-29.6862, d47, None),
        (52.765, 7.9436, 1.497),
        (-52.765, 0.2, None),
        (38.7667, 1.5, 1.738),  # 50
        (22.5249, 1.4284, None),
        (24.3675, 9.0664, 1.437),
        (-270.4096, d53, None),
        (INF, 25.0, 1.58913),
        (INF, 1.0, None),  # 55
        (INF, 3.0, 1.50847),
        (INF, d57, None),  # 57
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12253659B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
