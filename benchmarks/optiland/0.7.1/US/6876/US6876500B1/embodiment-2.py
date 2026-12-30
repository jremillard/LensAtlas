"""Telephoto lens, 2 elements, 6.79 mm, f/5.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.34  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-3.6664, 0.0, 0.18095, 0.0, -0.045645, 0.0, -0.00082493, 0.0, 0.0048394),
    2: (-0.929975, 0.0, 0.063126, 0.0, 0.15779, 0.0, -0.040507, 0.0, 0.017088),
    3: (-0.49354, -0.050729, 0.054714, -0.15489, 0.047304, 0.062181, 0.00061038, -0.021476, -0.0041619),
    4: (-13.392, -0.066929, 0.14304, -0.1831, 0.048379, 0.046011, -0.018285, -0.010159, 0.0029977),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.3457, 1.2, 1.49023),  # 1
    (1.5589, 0.6, None),
    (4.5101, 0.7, 1.49023),
    (4.116, 3.35, None),
    (INF, 0.3, 1.5168),  # 5
    (INF, 0.001712, None),  # 6
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6876500B1/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
