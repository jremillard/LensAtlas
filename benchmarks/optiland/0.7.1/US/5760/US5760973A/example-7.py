"""Camera lens, 8 elements, 28.2 mm, f/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14
    1: (16.78429,),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.8747, -3.3198e-05, -6.4326e-07, 2.2068e-08, -3.1662e-10),
    12: (0.528, -9.342e-05, 1.4922e-06, -7.0629e-08, 7.4218e-10),
}  # fmt: skip


def rows(d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-22.251, 1.3, 1.54814),  # 1
        (37.536, 0.05, None),
        (11.759, 3.39, 1.72593),
        (-13.236, 0.8, 1.75054),
        (-29.401, 1.0, None),  # 5
        (INF, 2.3, None),
        (-9.41, 0.9, 1.48749),
        (101.51, 0.05, None),
        (56.392, 3.5, 1.8346),
        (-7.615, 0.8, 1.79341),  # 10
        (-15.887, 3.1, None),
        (-9.329, 0.1, 1.5194),
        (-8.968, 0.9, 1.61293),
        (-18.232, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5760973A/example-7")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
print(json.dumps(out))
