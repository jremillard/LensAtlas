"""Pickup lens for a small camera, 4 elements, 3.315 mm, f/3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.104, 0.00522, 0.00791, -0.006954, 0.004333),
    2: (0.0, -0.06185, 0.01315, 0.02472, -0.0144),
    5: (0.0, -0.05248, 0.002277, 0.077, -0.03259),
    6: (0.0, 0.04753, 0.046, -0.009776, 0.01911),
    7: (0.0, 0.1339, 0.02823, 0.0205, -0.04348),
    10: (-0.5752, 0.05063, 0.004741, -0.0002453, 0.0006564),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-1.72, 0.72, 1.53),  # 1
    (-2.53, 0.35, None),
    (INF, 0.05, None),
    (INF, 0.04, None),
    (1.46, 0.81, 1.53),  # 5
    (-2.7, 0.27, None),
    (-1.23, 0.63, 1.583),
    (2.38, 0.036, None),
    (2.375, 1.4, 1.53),
    (-2.11, 0.7574, None),  # 10
    (INF, 0.6, 1.523),
    (INF, 0.9999665, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7009783B2/table-1")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
