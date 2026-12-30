"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 14. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (102.0, -1.3592e-07, 5.44483e-11, 5.11768e-15, 4.24992e-18),
    16: (-2000.0, 3.95527e-07, 1.29353e-11, 2.57261e-14, 5.92184e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (247.63993, 17.0, 1.6968),  # 1
    (869.53816, 0.1, None),
    (180.49687, 5.0, 1.61293),
    (59.1565, 21.82, None),
    (394.02309, 4.0, 1.63854),  # 5
    (71.68554, 93.0, None),
    (779.91992, 14.0, 1.80518),
    (-123.1069, 11.71, None),
    (INF, 62.12, None),
    (-61.94791, 2.8, 1.80518),  # 10
    (132.49952, 25.5, 1.713),
    (-60.68283, 0.1, None),
    (128.0233, 24.23, 1.6779),
    (-144.33425, 0.12, None),
    (-545.16245, 3.58, 1.49154),  # 15
    (1525.448159, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.50145, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-14")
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
