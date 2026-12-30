"""Wide-angle lens, 3 elements, 0.44 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.022  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.88843, -0.00625084, -0.229665, 0.229131, -0.0718359),
    2: (-0.957219, 3.27896, -33.718, 707.54, -2930.64),
    3: (-1.55089, 2.97762, 11.0426, 121.348, -1152.25),
    4: (-1.0, 7.14909, -1352.37, 169735.0, -7042110.0),
    6: (57.9795, -3.55947, -10.2957, 847.371, -5506.79),
    7: (-0.778663, -0.649789, 1.61031, -62.8308, -104.925),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.4303, 0.324, 1.544),  # 1
    (0.24458, 0.384, None),
    (0.44771, 0.475, 1.634),
    (1.4216, 0.011, None),
    (INF, 0.092, None),  # 5
    (-4.171, 0.49, 1.514),
    (-0.33325, 0.12, None),
    (INF, 0.2, 1.517),
    (INF, 0.12, None),
    (INF, 0.4, 1.517),  # 10
    (INF, 0.124, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-1")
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
