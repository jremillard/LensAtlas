"""Projection lens with plastic aspheres, 53 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.88003, -1.2448, 1.4236, -0.88206, 0.0),
    4: (0.0, 0.81518, -1.2137, 1.0032, -0.73148, 0.0),
    7: (0.0, 0.52058, 0.24897, 0.4964, -1.9342, 2.013),
    8: (0.0, 0.60791, 0.38175, 0.49587, -1.2329, 0.82884),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-6.271, 0.1239, 1.57135),  # 1
    (0.9877, 0.1727, None),
    (20.4039, 0.1735, 1.491),
    (1.9497, 0.7999, None),
    (4.5264, 0.3167, 1.713),  # 5
    (-1.9081, 2.2517, None),
    (12.1403, 0.1425, 1.491),
    (-6.21, 0.0099, None),
    (1.9305, 0.2979, 1.713),
    (-1.1767, 0.0501, 1.68893),  # 10
    (1.2792, 0.5284, None),
    (2.6613, 0.3341, 1.62041),
    (-1.7543, 0.5404, None),
    (INF, 1.2147, 1.51633),
    (INF, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7310188B2/example-4")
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
