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
    6: (0.06867, -0.000340959, 2.39255e-06, -2.03951e-06, -5.59601e-08),
    7: (-3.66204, 0.00112755, -8.35946e-05, 7.18843e-07, -8.40703e-08),
    10: (2.38236, 0.00310131, -0.00018845, 4.20285e-06, -2.32709e-07),
    11: (-18.4492, 0.00186449, 3.46051e-05, 1.1883e-06, -3.7539e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (12.303, 1.2, 1.51633),  # 1
    (3.676, 3.68, None),
    (-4.559, 3.0, 1.816),
    (-6.494, 1.31, None),
    (INF, 0.1, None),  # 5
    (7.32, 2.65, 1.51823),
    (-8.687, 1.17, None),
    (10.795, 1.2, 1.95906),
    (5.541, 0.16, None),
    (7.511, 2.77, 1.497),  # 10
    (-15.372, 6.25, None),
    (INF, 0.4, 1.51633),
    (INF, 0.12, None),  # 13
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11249285B2/example-2")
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
