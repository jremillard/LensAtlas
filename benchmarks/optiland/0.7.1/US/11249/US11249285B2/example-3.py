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
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.4648, -3.2358e-05, -1.1609e-05, -1.0817e-06, -2.9267e-08),
    7: (0.0, -0.00055985, 1.5982e-05, -2.0882e-06, 0.0),
    10: (-2.5229, 0.00063648, 1.7058e-05, -1.8201e-06, -5.8648e-08),
    11: (1.0, 0.00054872, -2.7694e-05, 3.9109e-06, -3.03e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (8.402, 3.5, 1.48749),  # 1
    (3.503, 3.2, None),
    (-4.704, 3.47, 1.804),
    (-8.424, 0.1, None),
    (INF, 0.1, None),  # 5
    (17.081, 2.2, 1.603),
    (-18.466, 0.1, None),
    (10.273, 2.62, 1.95906),
    (5.74, 0.1, None),
    (5.203, 3.3, 1.51633),  # 10
    (-8.214, 8.28, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-3")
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
