"""Infrared camera lens, 3 elements, 3.61 mm, f/2.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.94  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-3.524, -0.079, -0.013, -0.041, 0.077, -0.024),
    5: (-3.094, -0.089, 0.025, -0.004198, -0.00123, 0.001801),
    6: (-200.0, -0.06, -0.001064, 0.014, -0.007147, 0.001066),
    7: (-9.802, -0.071, 0.018, -0.003954, 0.0003537, -4.087e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.16, None),  # 1
    (2.304, 1.15, 1.73),
    (7.624, 0.81, None),
    (-2.098, 1.04, 1.81),
    (-1.328, 0.06, None),  # 5
    (7.349, 0.73, 1.69),
    (1.911, 0.5, None),
    (INF, 0.3, 1.52),
    (INF, 0.36, None),
    (INF, 0.4, 1.52),  # 10
    (INF, 0.125, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12181645B2/embodiment-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
