"""Close-up lens with a prism, 5 elements, 0.719 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.035  # no value depends on it
DISTANCE = 5.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -0.00762116, -0.000223578, 0.000868256, -0.000198761),
    12: (0.0, 0.016986, -0.00151621, 0.00192114, -0.00037334),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.144, 1.0, 1.7859),  # 1
    (1.728, 1.5, None),
    (12.292, 1.0, 1.60311),
    (1.908, 0.9, None),
    (-8.165, 1.3, 1.60311),  # 5
    (INF, 1.3, 1.60311),
    (-7.453, 0.2, None),
    (INF, 0.68, None),
    (5.599, 1.87, 1.60311),
    (-9.083, 0.81, None),  # 10
    (2.47, 1.5, 1.52542),
    (-4.657, 1.57, None),
    (INF, 0.5, 1.51633),
    (INF, 0.45, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7385769B2/example-3")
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
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["f_860nm"] = None  # this program cannot calculate it
print(json.dumps(out))
