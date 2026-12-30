"""Projection television lens, 106.287 mm F/1.15, embodiment 5. Optiland 0.7.1.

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
    1: (-76496.5, 2.85526e-08, 7.30268e-12, -1.18634e-15, 3.15567e-20),
    2: (99.9223, 7.95969e-08, 3.56754e-11, -7.05636e-15, 7.57821e-19),
    3: (-0.151018, -5.85677e-08, 1.78349e-11, -1.42113e-14, 2.87506e-18),
    4: (-1014.5, 5.14373e-07, 5.0868e-12, -2.10352e-15, 2.43371e-18),
    7: (0.172768, -3.46249e-06, 2.11443e-09, -1.03361e-12, 9.83104e-17),
    8: (0.0, -1.11968e-06, 8.40665e-10, -2.75243e-13, 3.50564e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5140.17, 7.0, 1.49383),  # 1
    (858.704, 120.0, None),
    (69.308, 24.22, 1.49383),
    (961.584, 8.77, None),
    (355.946, 15.4, 1.59143),  # 5
    (-187.109, 62.81, None),
    (-60.0, 4.0, 1.49383),
    (4498.121, 18.6, None),
    (INF, 11.3, 1.50701),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4704009A/embodiment-5")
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
