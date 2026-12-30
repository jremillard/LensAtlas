"""Compact projection television lens of three lenses, 111.992 mm F/1.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.200194, -1.78061e-07, -1.59536e-11, 2.76185e-15, -3.61813e-18),
    2: (0.0, 1.52329e-07, 5.7802e-11, -2.43279e-14, 4.32731e-18),
    5: (0.206888, -4.09241e-06, -8.62785e-10, 1.71913e-15, 6.53607e-16),
    6: (0.0, -4.82831e-06, 7.43592e-10, -7.10194e-14, -3.32847e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.514, 33.6, 1.49383),  # 1
    (760.731, 48.12, None),
    (141.464, 9.28, 1.59143),
    (-1870.233, 31.82, None),
    (-42.675, 4.0, 1.49383),  # 5
    (-441.527, 12.12, None),
    (INF, 11.3, 1.50701),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4690515A/embodiment-3")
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
