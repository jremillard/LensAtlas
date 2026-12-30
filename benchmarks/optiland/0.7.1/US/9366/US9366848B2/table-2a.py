"""Wafer lens of six parts, 1.902 mm f/2.4, 72 degrees, example 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.095  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.9365, 0.1608, 0.9143, -5.9352, 30.9975, -62.9746, 0.0),
    6: (-2.8798, 0.2217, -0.885, 13.0059, -59.8018, 99.1694, 0.0),
    7: (-71.4806, -1.8068, 12.245, -74.01, 274.4615, -480.428, 196.6328),
    11: (-3.8944, -0.7278, 0.9183, -1.134, 6.4505, -6.6272, 0.0),
    12: (0.0, -0.3916, -0.6202, 2.634, -2.6121, 0.7947, 0.0),
    16: (-6.5687, -0.3579, 0.3852, -0.3852, 0.2154, -0.0521, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.873, 0.212, 1.511),  # 1
    (INF, 0.0, None),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.02, 1.595),  # 5
    (4.531, 0.25, None),
    (-1.793, 0.02, 1.595),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.35, 1.52),  # 10
    (-0.49, 0.03, None),
    (-15.0, 0.02, 1.52),
    (INF, 0.0, None),
    (INF, 0.3, 1.517),
    (INF, 0.02, 1.52),  # 15
    (0.586, 0.383, None),
    (INF, 0.4, 1.517),
    (INF, 0.04, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9366848B2/table-2a")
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
