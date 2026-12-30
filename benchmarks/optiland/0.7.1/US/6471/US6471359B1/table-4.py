"""Wide projection lens for a flat television, 12.217 mm, field 79.7 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.61  # no value depends on it
DISTANCE = 550.0  # of the object

ASPHERES = {  # surface: K, A4, A6
    1: (1.573351, 6.74899e-06, -1.06946e-09),
    2: (-2.987658, 1.95198e-05, 4.28296e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (54.12247, 3.8, 1.492),  # 1
    (28.99368, 12.425458, None),
    (128.80707, 2.8, 1.7476),
    (30.1973, 15.338375, None),
    (93.37002, 2.6, 1.744),  # 5
    (34.96475, 13.233637, None),
    (-30.8413, 2.8, 1.572465),
    (-59.98418, 1.199447, None),
    (2514.57747, 5.073154, 1.582526),
    (-70.49557, 0.294997, None),  # 10
    (-2391.23133, 4.939323, 1.673148),
    (-71.08269, 64.0, None),
    (INF, 11.975729, None),
    (-135.05089, 2.8, 1.716998),
    (20.27637, 9.751138, 1.755199),  # 15
    (-64.39001, 6.181027, None),
    (266.53142, 8.609736, 1.487489),
    (-21.03469, 2.2, 1.755198),
    (42.95067, 8.702788, 1.487489),
    (-67.5945, 0.1, None),  # 20
    (-1291.24473, 4.176773, 1.516798),
    (-113.15583, 0.1, None),
    (89.76361, 8.998417, 1.578168),
    (-47.79363, 15.0, None),
    (INF, 1.0, 1.516798),  # 25
    (INF, 1.5, None),
    (INF, 31.3, 1.647689),
    (INF, 25.9, 1.846662),
    (INF, 0.7, 1.516798),
    (INF, 2.5, None),  # 30
    (INF, 1.1, 1.516798),
    (INF, 0.0, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6471359B1/table-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
