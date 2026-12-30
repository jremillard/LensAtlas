"""Wide-angle lens, 4 elements, 2.241 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-3.48666, -0.01033, -0.0009, 0.00029, -1.41e-05, 3.82e-08),
    2: (-0.64063, -0.02123, -0.09567, 0.064153, -0.02325, 0.00366),
    3: (1.454033, -0.12575, -0.06248, 0.105835, -0.05905, -1.35e-10),
    5: (-1.55905, -0.30333, -0.05131, 0.640072, -0.4416, 1.73e-10),
    6: (-25.4191, -0.11908, -0.05718, 0.119009, -0.05171, 0.00444),
    7: (-4.56782, -0.04369, -0.00995, 0.00981, -0.00239, 0.000143),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (2.9743, 0.8, 1.53048),  # 1
    (1.309, 0.8918, None),
    (2.8298, 0.8, 1.53048),
    (INF, 1.0391, 1.53048),
    (-1.4752, 0.2, None),  # 5
    (2.5485, 0.8, 1.632),
    (2.2141, 1.4999, None),  # 7
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9459431B2/example-3")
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
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
