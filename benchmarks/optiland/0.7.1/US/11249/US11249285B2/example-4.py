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
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-2.19052, 0.0009027, -4.2e-06, -1.134e-06, -3.393e-08),
    7: (0.0, 0.001929, -8.131e-05, 1.646e-06, -7.612e-08),
    10: (0.36617, 0.002702, -0.0002153, -4.698e-07, -6.187e-08),
    11: (1.0, 0.003434, 5.346e-05, -1.551e-06, 4.036e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.06, 3.15, 1.51633),  # 1
    (4.567, 7.66, None),
    (-5.351, 3.0, 1.804),
    (-6.876, 1.0, None),
    (INF, 0.1, None),  # 5
    (5.711, 2.69, 1.53775),
    (-8.517, 1.56, None),
    (17.424, 1.2, 1.80809),
    (4.315, 0.1, None),
    (4.677, 3.54, 1.48749),  # 10
    (-527.796, 3.49, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-4")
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
