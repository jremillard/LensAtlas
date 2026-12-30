"""Tiny wafer lens for endoscopes, 0.451 mm f/3.3, field 110 degrees, example 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.023  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.6821, 2.9977, -322.1547, 7864.9826, -96105.453, 434407.37, 0.0),
    4: (-0.575, 0.428, -183.8806, 9016.2761, -193405.0, 1443867.6, 0.0),
    8: (-1.0648, -2.8303, 554.7405, -32309.038, 878282.32, -11133684.0, 53006285.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.3, 1.517),  # 1
    (INF, 0.02, 1.511),
    (0.235, 0.1814, None),
    (0.374, 0.0928, 1.59),
    (INF, 0.25, 1.517),  # 5
    (INF, 0.255, 1.517),
    (INF, 0.1008, 1.511),
    (-0.3227, 0.05, None),
    (INF, 0.405, 1.517),
    (INF, 0.4, 1.517),  # 10
    (INF, 0.045, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9798115B1/table-1a")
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
out["ttl"] = None  # this program cannot calculate it
print(json.dumps(out))
