"""Small fast projection lens f/1.1, 4.6 mm, embodiment 1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.6703, -0.001138, 0.0032, -0.001843, 0.0004352, -5.124e-05, 0.0),
    2: (-5.0, -0.00524, 0.0008058, -0.001171, 0.0002268, -1.784e-05, 0.0),
    3: (-0.886, 0.06397, -0.01751, 0.02478, -0.008481, 0.0009646, 0.0),
    4: (-2.581, -0.06725, 0.02759, 0.002443, -0.0003322, -0.0003589, 7.537e-05),
    5: (-0.3236, -0.02686, 0.006547, -0.001784, 0.0003428, -4.961e-05, 3.278e-06),
    6: (-5.494, -0.03663, 0.01173, -0.002885, 0.0003926, -3.093e-05, 1.087e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.83, 1.44, 1.545),  # 1
    (35.036, 1.636, None),
    (-1.05, 0.431, 1.636),
    (-1.181, 0.065, None),
    (3.547, 1.445, 1.636),  # 5
    (4.383, 0.931, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-1")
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
out["image"] = focus(lens)
print(json.dumps(out))
