"""Wide endoscope objective F/2.588 with an aspheric surface in front. Optiland 0.7.1.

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

ASPHERES = {  # surface: K, A2, A4, A6
    3: (-2.0, 0.016225, 0.050809, 3.4471e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (4.4865, 0.5982, 1.883),  # 1
    (2.0438, 0.5483, None),
    (INF, 1.1066, 1.49109),
    (1.0614, 1.7035, None),
    (1.7151, 0.2157, 1.7859),  # 5
    (1.4071, 0.6995, None),
    (-1.5783, 0.5555, 1.8061),
    (-1.4248, 0.0014, None),
    (INF, 0.0598, None),
    (-6.9401, 1.2961, 1.58913),  # 10
    (-1.2921, 1.2462, 1.66998),
    (-4.5383, 1.6131, None),
    (42.6826, 1.1465, 1.8061),
    (-5.2183, 0.1495, None),
    (4.2412, 1.8943, 1.60311),  # 15
    (-4.2412, 0.5982, 1.80518),
    (7.0478, 2.4845, None),
    (INF, 0.6979, 1.56384),
    (INF, 0.2364545, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4662725A/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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
