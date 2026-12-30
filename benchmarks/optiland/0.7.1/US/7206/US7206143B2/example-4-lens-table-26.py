"""Miniature camera lens, 4 elements, 4.7 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (17.7957, -0.027562, 0.018632, 0.005417),
    5: (0.0, -0.0009278, -0.032718, -0.0069954),
    6: (0.0, 0.12433, -0.05853, 0.0064773),
    7: (-0.6326, 0.0021163, 0.022047, -0.00045548),
    8: (-10.2521, -0.021092, -0.0071098, 0.0019136),
    9: (-5.5619, -0.025049, -0.00022085, 0.0001948),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.8735, 0.6993, 1.6516),  # 1
    (-30.6267, 0.2, None),
    (INF, 0.4494, None),
    (-4.3919, 0.6, 1.58423),
    (13.84, 0.2291, None),  # 5
    (-6.2424, 0.8024, 1.52542),
    (-2.1432, 0.202, None),
    (2.4555, 1.1643, 1.52542),
    (2.1552, 1.7537, None),
    (INF, 0.5, 1.51633),  # 10
    (INF, 0.2, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7206143B2/example-4-lens-table-26")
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
