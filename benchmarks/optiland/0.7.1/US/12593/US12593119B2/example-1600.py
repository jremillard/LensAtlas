"""Miniature camera lens with aspheric surfaces, 6 elements, 9.37 mm, f/1.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.949584  # from F/10, not given

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (0.0, 0.0003222, -0.0004323, 9.425e-05, -2.325e-05, 3.135e-06, -3.321e-07, 1.739e-08),
    3: (0.0, -0.001488, 0.002408, -0.001278, 0.0003596, -5.754e-05, 4.985e-06, -1.807e-07),
    4: (0.0, -0.03295, 0.01182, -0.003724, 0.0008317, -0.0001178, 9.389e-06, -3.464e-07),
    5: (0.0, -0.0367, 0.01014, -0.002509, 0.000246, 2.627e-05, -9.329e-06, 2.372e-07),
    6: (0.0, -0.004156, 0.0001429, 0.000254, -0.000319, 0.0001243, -2.388e-05, 1.773e-06),
    7: (0.0, -0.0149, 0.002801, -0.001612, 0.00044, -8.468e-05, 9.509e-06, -5.306e-07),
    8: (0.0, -0.02351, 0.00221, -0.0004348, 8.41e-05, -2.403e-05, 3.251e-06, -1.327e-07),
    9: (0.0, -0.01965, 0.0006792, 0.0003093, -0.0001002, 1.824e-05, -1.666e-06, 5.839e-08),
    10: (0.0, 0.006912, -0.001457, -0.0007604, 0.0001604, -3.126e-06, -1.293e-06, 7.684e-08),
    11: (0.0, 0.03911, -0.007011, 0.0004579, 4.776e-05, -9.884e-06, 5.758e-07, -1.089e-08),
    12: (0.0, 0.0003459, -0.00514, 0.001727, -0.0002634, 2.08e-05, -8.2e-07, 1.276e-08),
    13: (0.0, -0.03175, 0.004512, -0.0005677, 5.143e-05, -3.272e-06, 1.216e-07, -1.885e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -1.122, None),  # 1
    (3.227, 1.443, 1.53),
    (18.976, 0.017, None),
    (3.461, 0.284, 1.66),
    (2.252, 1.075, None),  # 5
    (13.144, 0.808, 1.57),
    (52.54, 0.551, None),
    (5.277, 0.361, 1.59),
    (6.014, 0.934, None),
    (-53.694, 0.604, 1.54),  # 10
    (-3.798, 0.499, None),
    (-8.2, 0.499, 1.53),
    (4.791, 2.333, None),
    (INF, 0.21, 1.52),
    (INF, 0.39, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12593119B2/example-1600")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
radius, thickness, index = ROWS[11]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[12][0], 0.0, None)], first=12))
lens = build(ROWS, angle=40.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
