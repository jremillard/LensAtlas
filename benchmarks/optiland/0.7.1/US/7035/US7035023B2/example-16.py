"""Miniature camera lens, 3 elements, 3.7 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.990592, -0.0225054, -0.0454899, 0.0463515, -0.0469035),
    3: (-7.09828, -0.254234, 0.106505, 0.0298728, -0.0367516),
    4: (-3.93497, -0.312939, 0.362234, -0.157703, 0.0219663),
    5: (1.41211, -0.0514026, 0.0820506, -0.0241747, 0.00373633),
    6: (-4.37315, -0.0250635, -0.000773309, 0.00134337, -0.000433101),
    7: (-0.822941, -0.0601651, 0.00912086, -0.00139839, 3.10504e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.47, None),  # 1
    (2.364, 1.45, 1.58913),
    (-1.041, 0.18, None),
    (-0.658, 0.8, 1.81474),
    (-4.29, 0.3, None),  # 5
    (1.107, 1.1, 1.58313),
    (2.255, 1.6, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7035023B2/example-16")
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
