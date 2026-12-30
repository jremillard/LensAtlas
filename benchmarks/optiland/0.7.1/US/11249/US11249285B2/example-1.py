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
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.04523, -0.000347616, -2.28025e-06, -3.31707e-07, -6.09738e-08),
    7: (-0.5085, 0.000969496, -3.50464e-05, -3.07315e-07, -2.38562e-08),
    10: (1.98738, 0.00223519, -8.94522e-05, -8.8395e-07, -3.5138e-07),
    11: (-101.648, 0.00182948, 3.19649e-05, 3.65492e-06, -5.45364e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (9.166, 1.2, 1.713),  # 1
    (4.109, 5.53, None),
    (-4.819, 2.67, 1.816),
    (-6.196, 0.78, None),
    (INF, 0.1, None),  # 5
    (7.084, 2.52, 1.618),
    (-12.006, 1.49, None),
    (9.642, 1.2, 1.95906),
    (4.611, 0.3, None),
    (6.873, 2.39, 1.51633),  # 10
    (-26.522, 5.3, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-1")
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
