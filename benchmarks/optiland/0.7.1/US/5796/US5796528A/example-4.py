"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.1382e-06, 0.00019025, -1.0961e-06, 0.0),
    6: (0.0, -0.00016237, -1.7816e-05, 5.6723e-06, -1.8854e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (5.3858, 0.75, 1.48749),  # 1
    (2.2087, 3.524, None),
    (INF, 2.8368, None),
    (-13.9329, 2.2945, 1.56384),
    (-4.7666, 0.3498, None),  # 5
    (10.7164, 5.6388, 1.56384),
    (-3.9559, 0.85, 1.84666),
    (-8.1556, 1.5, None),
    (INF, 1.6, 1.51633),
    (INF, 2.3, 1.54771),  # 10
    (INF, 1.5, None),
    (INF, 0.75, 1.48749),
    (INF, 1.2151, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796528A/example-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["bf"] = focus(lens)
print(json.dumps(out))
