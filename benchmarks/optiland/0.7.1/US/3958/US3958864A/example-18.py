"""Camera lens, 9 elements, 1 mm, f/2.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4
    13: (-1.0, -0.1360417),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.3064, 0.07701, 1.713),  # 1
    (0.9426, 0.49715, None),
    (-3.4587, 0.78358, 1.713),
    (-2.2496, 0.21166, None),
    (0.9193, 0.0881, 1.788),  # 5
    (0.665, 0.3294, None),
    (1.219, 0.3184, 1.744),
    (-0.846, 0.4871, 1.534),
    (7.7566, 0.1832, None),
    (-1.275, 0.108, 1.945),  # 10
    (3.255, 0.16275, 1.714),
    (2.8504, 0.03215, None),
    (9.575, 0.1221, 1.788),
    (-1.395, 0.00215, None),
    (-11.579, 0.13515, 1.788),  # 15
    (-1.241121, 1.3448, None),  # 16
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3958864A/example-18")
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
