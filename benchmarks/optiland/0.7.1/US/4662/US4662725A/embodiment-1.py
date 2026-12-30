"""Wide endoscope objective F/2.544 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0070488, 0.00017289),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (6.1789, 0.7129, 1.883),  # 1
    (3.811, 0.5704, None),
    (16.0271, 0.6654, 1.49109),
    (2.2192, 1.1407, None),
    (9.506, 0.9506, 1.80518),  # 5
    (-9.5066, 0.3802, 1.7725),
    (4.3058, 2.6617, None),
    (-1.3401, 0.9506, 1.8061),
    (-1.73, 0.3327, None),
    (INF, 0.057, None),  # 10
    (-6.6171, 1.2358, 1.58913),
    (-1.232, 1.1882, 1.66998),
    (-4.3271, 1.5381, None),
    (40.6961, 1.0932, 1.8061),
    (-4.9754, 0.1426, None),  # 15
    (4.0439, 1.8061, 1.60311),
    (-4.0439, 0.5704, 1.80518),
    (6.7198, 2.3698, None),
    (INF, 0.6654, 1.56384),
    (INF, -0.02389899, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-1")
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
