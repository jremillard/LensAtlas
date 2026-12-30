"""Wide-angle lens for an image sensor, 5.15 mm, f/2.8, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -0.000811, 6.3995e-08, -1.6766e-05, 1.1751e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.0488, 0.75, 1.51742),  # 1
    (3.9076, 3.8, None),
    (-61.657, 1.9, 1.84666),
    (-8.1908, 2.3854, None),
    (INF, 1.2569, None),  # 5
    (-5.3626, 0.8, 1.84666),
    (14.0, 3.0, 1.72916),
    (-5.523, 0.2, None),
    (17.1996, 3.2, 1.56384),
    (-8.2837, 1.5, None),  # 10
    (INF, 1.6, 1.51633),
    (INF, 2.3, 1.54771),
    (INF, 1.5, None),
    (INF, 0.75, 1.48749),
    (INF, 1.214, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5796528A/example-7")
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
