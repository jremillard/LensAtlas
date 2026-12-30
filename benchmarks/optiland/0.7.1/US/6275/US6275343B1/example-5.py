"""Telecentric projector lens with prism, 14 mm F/3, example 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.7  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, 2.7414e-06, -1.4397e-08, -3.4547e-11),
    8: (0.0, 1.6008e-06, 7.8596e-08, -7.2404e-10),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (66.288, 3.5, 1.48749),  # 1
    (22.848, 8.0, None),
    (35.813, 4.5, 1.493),
    (15.722, 37.0, None),
    (22.037, 2.5, 1.834),  # 5
    (15.205, 2.2, None),
    (INF, 0.0, None),
    (20.985, 2.5, 1.80358),
    (630.14, 11.5, None),
    (-43.196, 2.2, 1.7552),  # 10
    (19.887, 9.0, 1.618),
    (-26.241, 0.3, None),
    (145.159, 2.0, 1.6815),
    (30.38, 4.3, None),
    (106.267, 6.4, 1.4931),  # 15
    (-40.27, 0.3, None),
    (32.827, 9.5, 1.4931),
    (-72.527, 9.0, None),
    (INF, 27.0, 1.5168),
    (INF, 0.923143, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6275343B1/example-5")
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
print(json.dumps(out))
