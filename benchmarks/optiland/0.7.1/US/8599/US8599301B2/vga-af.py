"""Camera lens with a liquid-like focusing layer, 1.5 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.08  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    1: (0.0, 0.04, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, 0.0, 0.2153, -0.4558, 0.5998, 0.01651),
    5: (0.0, 0.0, -1.302, 0.3804, 0.271, -3.341),
    6: (0.0, 0.3325, -2.274, -5.859, 25.5, -50.31),
    7: (0.0, 0.7246, -0.5474, -1.793, 0.6142, -70.88),
    8: (0.0, 0.0, 1.017, 9.634, -62.33, 81.79),
    9: (0.0, 0.0, -11.69, 56.16, -115.0, 85.75),
    10: (0.0, 0.6961, -2.4, 0.5905, 6.77, -7.627),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.06, 1.43),  # 1
    (INF, 0.2, 1.526),
    (INF, 0.05, None),
    (0.8414661, 0.3366751, 1.37),
    (0.7257141, 0.4340219, 1.62),  # 5
    (0.6002909, 0.2037323, 1.37),
    (1.128762, 0.3617095, 1.62),
    (1.872443, 0.65, 1.37),
    (-6.776813, 0.03803262, 1.62),
    (2.223674, 0.2159973, 1.37),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8599301B2/vga-af")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
out["image"] = focus(lens)
print(json.dumps(out))
