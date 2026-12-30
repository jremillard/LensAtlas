"""Wide endoscope objective F/2.581 with an aspheric surface in front. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.0092329, -0.00022743),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.3716, 0.7992, 1.883),  # 1
    (17.982, 0.0999, None),
    (12.0112, 0.6993, 1.49109),
    (4.995, 0.3996, 1.8061),
    (2.4975, 0.7992, None),  # 5
    (19.2639, 0.3996, 1.883),
    (1.9643, 2.3429, None),
    (15.5038, 0.5455, 1.7859),
    (-84.2272, 0.5669, None),
    (-1.92, 1.0992, 1.8061),  # 10
    (-2.3493, 0.3497, None),
    (INF, 0.0599, None),
    (-6.954, 1.2987, 1.58913),
    (-1.2947, 1.2488, 1.66998),
    (-4.5475, 1.6164, None),  # 15
    (42.7682, 1.1489, 1.8061),
    (-5.2288, 0.1499, None),
    (4.2498, 1.8981, 1.60311),
    (-4.2498, 0.5994, 1.80518),
    (7.0619, 2.4895, None),  # 20
    (INF, 0.6993, 1.56384),
    (INF, 0.08419248, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-8")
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
