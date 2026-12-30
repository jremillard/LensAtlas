"""Wide-angle projection lens with room for a mirror, 88.6 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15
    1: (-1.7319, 0.044217, 0.016343, -0.0024219, -0.0020964, 6.1676e-05, 0.00019917, 4.2156e-06, -1.1048e-05, -9.5314e-07, 5.4029e-07, -1.2984e-08, -4.1142e-10, -6.2779e-10),
    2: (-0.6596, 0.041574, 0.017776, -0.0012588, -0.001661, -0.00012156, 5.1895e-05, 5.4903e-06, 5.5479e-06, 2.0401e-06, -1.1125e-06, -3.299e-09, -3.8271e-09, 5.5742e-09),
    10: (0.0, 0.0, 0.058879, 0.0, 0.010139, 0.0, -0.0060323, 0.0, -0.00065869, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 0.0, 0.072023, 0.0, 0.013717, 0.0, -0.0023093, 0.0, -0.0021867, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-3.3381, 0.6176, 1.491),  # 1
    (-6.4393, 1.3709, None),
    (-23.8106, 0.2583, 1.63854),
    (2.6183, 10.6833, None),
    (7.9882, 0.2976, 1.80518),  # 5
    (-32.0648, 0.575, None),
    (INF, 1.3475, None),
    (INF, 0.4047, None),
    (INF, 1.0668, None),
    (-11.5612, 0.2583, 1.491),  # 10
    (-11.6823, 0.2206, None),
    (17.6272, 0.5701, 1.51633),
    (-2.0796, 0.1123, 1.834),
    (2.7989, 0.8574, 1.48749),
    (-2.9115, 0.5508, None),  # 15
    (19.0041, 0.8615, 1.48749),
    (-2.4887, 1.735, None),
    (INF, 2.0213, 1.80518),
    (INF, 2.4705, 1.61272),
    (INF, 0.0, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7289270B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["image"] = focus(lens)
print(json.dumps(out))
