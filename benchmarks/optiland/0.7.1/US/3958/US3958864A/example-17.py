"""Camera lens, 10 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    15: (-1.0, -0.1645779),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.5188, 0.08471, 1.713),  # 1
    (0.9116, 0.47714, None),
    (-3.1396, 0.49928, 1.717),
    (-2.1185, 0.1726, None),
    (0.8843, 0.0701, 1.788),  # 5
    (0.6547, 0.32675, None),
    (1.0664, 0.31445, 1.744),
    (-0.8614, 0.06994, 1.58),
    (12.362, 0.07663, None),
    (-6.894, 0.10818, 1.57),  # 10
    (-1.9554, 0.17054, None),
    (-0.9923, 0.22051, 1.733),
    (-1.0094, 0.05405, 1.823),
    (2.1121, 0.05038, None),
    (26.881, 0.10941, 1.788),  # 15
    (-1.2075, 0.00191, None),
    (-3.006, 0.10319, 1.788),
    (-1.061803, 1.3448, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-17")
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
out["bf"] = focus(lens)
print(json.dumps(out))
