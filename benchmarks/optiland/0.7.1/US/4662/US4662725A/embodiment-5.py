"""Wide endoscope objective F/2.374 with an aspheric surface in front. Optiland 0.7.1.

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
    4: (-1.0, -0.0011001, 0.00017844),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (7.5512, 0.8091, 1.883),  # 1
    (4.2225, 0.9277, None),
    (5.9331, 0.7551, 1.49109),
    (1.7136, 1.1327, None),
    (4.315, 1.1866, 1.80518),  # 5
    (-10786.4078, 0.4315, 1.7725),
    (3.3104, 3.5548, None),
    (-1.5102, 1.0787, 1.8061),
    (-1.9929, 0.3776, None),
    (INF, 0.7704, 1.51633),  # 10
    (INF, 1.541, None),
    (-23.212, 0.6164, 1.78472),
    (7.7327, 1.541, 1.6968),
    (-4.6245, 0.3082, None),
    (5.0791, 2.0032, 1.58913),  # 15
    (-3.6013, 0.6164, 1.78472),
    (-7.7928, 3.618507, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-5")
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
