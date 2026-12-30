"""Miniature camera lens, 3 elements, 3.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (7.7613, -0.2065, 0.23824, -1.1397, 0.83716),
    3: (-2.9922, -0.1918, -0.020698, 0.047778, -0.07077),
    4: (0.0, 0.0085549, -0.0033173, 0.020235, -0.0049724),
    5: (-5.4085, -0.0098822, 0.038108, -0.02311, 0.0062728),
    6: (0.0, -0.060997, 0.035388, -0.0093482, 0.00051984),
    7: (-21.9717, -0.038938, 0.017109, -0.00126, -0.00045069),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-7.5279, 1.075, 1.52542),
    (-0.7163, 0.101, None),
    (-12.1467, 0.6, 1.58423),
    (0.8291, 0.6439, None),  # 5
    (3.4262, 1.2447, 1.52542),
    (-3.5308, 0.5, None),
    (INF, 1.0, 1.51633),
    (INF, 0.3259, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7301712B2/example-1-lens-table-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
