"""Camera lens, 5 elements. Optiland 0.7.1.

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
    6: (0.09831, -0.00032578, -1.2959e-06, -2.5238e-07, -2.7034e-08),
    7: (-0.36775, 0.00095732, -3.3435e-05, -2.1182e-08, -4.986e-09),
    10: (2.01855, 0.0023544, -9.0375e-05, 1.6729e-06, -3.4429e-07),
    11: (-757.21817, 0.0021657, 2.6792e-05, 1.7784e-06, -1.9782e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.07, 1.2, 1.6223),  # 1
    (4.416, 5.58, None),
    (-5.48, 3.0, 1.816),
    (-7.246, 1.98, None),
    (INF, 0.1, None),  # 5
    (7.684, 3.08, 1.618),
    (-11.719, 1.54, None),
    (8.976, 1.2, 1.95906),
    (4.626, 0.27, None),
    (6.837, 2.32, 1.53775),  # 10
    (-66.253, 5.51, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-11")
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
