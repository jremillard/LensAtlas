"""Projection television lens corrected for color, with 5 lenses, f = 105.6 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (1.33, 1.24e-07, -2.17e-11, 5.45e-15, -4.51e-19),
    4: (-0.01, 2.9e-07, 7.47e-11, -2.33e-14, 3.49e-19),
    7: (0.01, -5.63e-08, -1.95e-11, -1.23e-14, -1.1e-18),
    9: (0.01, -3.78e-06, 1.51e-09, 7.12e-15, -4.59e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 11.5, 1.491),  # 1
    (-387.566, 117.12, None),
    (68.24, 32.24, 1.491),
    (-282.458, 6.244, None),
    (-153.14, 5.0, 1.589),  # 5
    (INF, 0.1, None),
    (146.416, 16.0, 1.491),
    (-150.107, 47.518, None),
    (-48.836, 2.0, 1.491),
    (INF, 4.758716, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4815831A/table-2")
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
