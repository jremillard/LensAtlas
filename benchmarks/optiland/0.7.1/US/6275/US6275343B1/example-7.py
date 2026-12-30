"""Telecentric projector lens with prism, 13.6 mm F/3, example 7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.68  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0, -5.5889e-06, -9.7883e-09, 3.6472e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (59.146, 4.0, 1.48749),  # 1
    (26.131, 13.2, None),
    (234.521, 5.0, 1.4927),
    (18.311, 45.0, None),
    (28.986, 3.0, 1.85),  # 5
    (20.434, 1.2, None),
    (INF, 1.0, None),
    (34.655, 3.5, 1.7552),
    (-179.597, 15.0, None),
    (55.466, 1.9, 1.6815),  # 10
    (31.369, 2.0, None),
    (34.655, 6.0, 1.4931),
    (-34.368, 0.3, None),
    (-92.901, 2.0, 1.6815),
    (30.965, 2.1, None),  # 15
    (31.751, 7.0, 1.4931),
    (-39.828, 0.3, None),
    (756.842, 2.4, 1.6815),
    (27.062, 4.1, None),
    (76.47, 5.0, 1.4931),  # 20
    (-49.975, 0.3, None),
    (37.566, 5.0, 1.4931),
    (-235.184, 8.0, None),
    (INF, 33.0, 1.5168),
    (INF, 1.156688, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6275343B1/example-7")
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
