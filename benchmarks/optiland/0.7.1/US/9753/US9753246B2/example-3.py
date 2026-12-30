"""Eyepiece for an electronic viewfinder, 3 elements, 24.33 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (-0.75377, -8.5196e-05, 1.1324e-06, -1.6074e-08),
    3: (0.29364, 6.0351e-05, 7.8459e-07, -1.7247e-08),
    5: (-0.96198, 0.0002167, -9.9368e-07, 4.1222e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 18.0, None),  # 1
    (12.09967, 6.0, 1.4911),
    (-22.86389, 1.95, None),
    (20.0, 2.8, 1.6355),
    (5.81721, 4.0, None),  # 5
    (11.56718, 3.9, 1.5346),
    (586.95141, 9.29, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9753246B2/example-3")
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
out["image"] = None  # this program cannot calculate it
print(json.dumps(out))
