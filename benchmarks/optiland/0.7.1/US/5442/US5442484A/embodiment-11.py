"""Projection television lens with gap for a mirror, 41.02 mm F/4.5, embodiment 11. Optiland 0.7.1.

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
    15: (102.60548, 3.26666e-08, 7.6066e-11, 1.05266e-14, 9.18507e-18),
    16: (-2000.0, 4.0805e-07, 5.35449e-11, 4.45331e-14, 5.17802e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (207.13526, 18.0, 1.6968),  # 1
    (758.25591, 0.1, None),
    (185.17029, 5.0, 1.61293),
    (58.1406, 22.16, None),
    (469.20601, 4.0, 1.63854),  # 5
    (71.34215, 95.0, None),
    (278.16884, 14.0, 1.69894),
    (-115.96523, 3.31, None),
    (INF, 58.35, None),
    (-57.07889, 5.68, 1.84666),  # 10
    (186.26313, 26.16, 1.6968),
    (-57.43884, 0.1, None),
    (123.85803, 23.0, 1.62299),
    (-141.04934, 0.1, None),
    (-508.72473, 3.0, 1.49154),  # 15
    (-1162.01899, 20.0, None),
    (INF, 71.0, 1.5168),
    (INF, 16.38119, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5442484A/embodiment-11")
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
