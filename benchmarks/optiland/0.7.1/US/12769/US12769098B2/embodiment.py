"""Small wide projection lens with prism, 3.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.815, 2.08e-06, -5e-10, 2.04e-13),
    2: (-0.765, 3.24e-06, 1.03e-06, 2.05e-09),
    13: (-8.07, -6.01e-05, 5.43e-06, -1.06e-08),
    14: (-3.52, -1.45e-05, 5.02e-08, -1.88e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.35, 1.53, 1.531),  # 1
    (5.236, 6.21, None),
    (-90.89, 1.2, 1.497),
    (6.522, 6.0, None),
    (12.22, 3.39, 1.74),  # 5
    (-233.8, 3.56, None),
    (INF, 3.22, None),
    (62.2, 3.66, 1.52),
    (-4.98, 0.991, 1.86),
    (-17.89, 0.1856, None),  # 10
    (-58.77, 2.89, 1.52),
    (-8.89, 0.198, None),
    (17.0, 2.569, 1.5),
    (-14.157, 1.698, None),
    (INF, 10.0, 1.622),  # 15
    (INF, 0.5, None),
    (INF, 0.7, 1.51),
    (INF, 0.6193, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12769098B2/embodiment")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_front"] = focal_length(build(ROWS[0:6], first=1))
print(json.dumps(out))
