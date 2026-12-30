"""Wide endoscope objective F/2.531 with an aspheric surface in front. Optiland 0.7.1.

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
    1: (-2.0, 0.013075),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.6186, 1.49109),  # 1
    (1.6347, 0.8247, None),
    (5.4807, 0.5155, 1.883),
    (2.6388, 1.9166, None),
    (INF, 0.5155, 1.7859),  # 5
    (INF, 0.5826, None),
    (-1.5709, 1.134, 1.8061),
    (-1.9679, 0.0014, None),
    (INF, 0.0617, None),
    (-7.1548, 1.3362, 1.58913),  # 10
    (-1.3321, 1.2848, 1.66998),
    (-4.6787, 1.663, None),
    (44.0027, 1.182, 1.8061),
    (-5.3797, 0.1542, None),
    (4.3724, 1.9529, 1.60311),  # 15
    (-4.3724, 0.6167, 1.80518),
    (7.2658, 2.5614, None),
    (INF, 0.7195, 1.56384),
    (INF, 0.09835375, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-3")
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
