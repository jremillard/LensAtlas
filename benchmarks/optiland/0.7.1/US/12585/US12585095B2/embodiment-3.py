"""Small fast projection lens f/1.1, 4.6 mm, embodiment 3. Optiland 0.7.1.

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
    1: (-0.7324, -0.001259, 0.002919, -0.001905, 0.0004359, -4.51e-05, 0.0),
    2: (-4.761, -0.004363, 0.00113, -0.001129, 0.0002267, -1.936e-05, 0.0),
    3: (-0.8857, 0.06407, -0.01779, 0.02476, -0.008444, 0.0009533, 0.0),
    4: (-2.519, -0.06779, 0.02771, 0.002484, -0.0003883, -0.000404, 7.779e-05),
    5: (0.8146, -0.0228, 0.006046, -0.001953, 0.0003601, -4.354e-05, 2.249e-06),
    6: (0.003757, -0.03567, 0.01119, -0.002848, 0.0003973, -3.128e-05, 1.061e-06),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.124, 1.312, 1.545),  # 1
    (124.096, 1.93, None),
    (-1.061, 0.381, 1.636),
    (-1.15, 0.065, None),
    (3.82, 1.554, 1.636),  # 5
    (4.805, 0.858, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-3")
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
