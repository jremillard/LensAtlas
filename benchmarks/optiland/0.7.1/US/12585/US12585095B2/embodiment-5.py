"""Small fast projection lens f/1.1, 4.6 mm, embodiment 5. Optiland 0.7.1.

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
    1: (-0.8097, -0.003447, 0.004555, -0.002147, 0.0004571, -4.593e-05, 0.0),
    2: (-5.01, -0.006084, 0.001964, -0.001068, 0.0001591, -1.183e-05, 0.0),
    3: (-0.8369, 0.09149, -0.0267, 0.02476, -0.008081, 0.0009414, 0.0),
    4: (-2.452, -0.05077, 0.02268, 0.002078, -0.0008299, -0.0001324, 4.267e-05),
    5: (-0.9256, -0.02152, 0.008693, -0.002465, 0.0003974, -3.249e-05, 1.01e-06),
    6: (0.4819, -0.03239, 0.01178, -0.003011, 0.0004276, -3.137e-05, 8.91e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.975, 1.302, 1.545),  # 1
    (29.868, 1.858, None),
    (-1.039, 0.433, 1.636),
    (-1.2, 0.065, None),
    (3.229, 1.33, 1.636),  # 5
    (5.358, 1.11, None),
    (INF, 0.7, 1.516),
    (INF, 0.2, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12585095B2/embodiment-5")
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
