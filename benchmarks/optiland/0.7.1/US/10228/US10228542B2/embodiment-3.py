"""Infrared lens, 4 elements, 4.491 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.08116, -0.0086497, -0.0060209, 0.0098734, -0.016709, 0.0080128),
    3: (-7.4271, 0.039108, -0.044722, 0.004557, 0.070047, -0.047047),
    5: (-49.678, -0.021013, -0.041191, -0.20905, 0.39413, -0.11814),
    6: (-11.307, -0.036265, -0.1327, 0.29832, -0.48983, 0.40681),
    7: (-54.696, -0.34334, 0.52882, -0.87206, 0.76893, -0.39038),
    8: (-0.37927, 0.0082219, 0.0048017, 0.060831, -0.039802, 0.0047576),
    9: (-0.053525, -0.11857, 0.077436, -0.018065, 0.00178, -5.2416e-05),
    10: (-1.5617, -0.10495, 0.038599, -0.01041, 0.0014348, -7.4041e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0, None),  # 1
    (1.372, 0.843, 1.5364),
    (2.606, 0.162, None),
    (INF, 0.105, None),
    (4.095, 0.35, 1.6162),  # 5
    (4.839, 0.433, None),
    (-2.66, 0.389, 1.6162),
    (-1.938, 0.573, None),
    (-4.383, 0.663, 1.6162),
    (6.96, 0.895, None),  # 10
    (INF, 0.21, 1.51),
    (INF, 0.075, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10228542B2/embodiment-3")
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
