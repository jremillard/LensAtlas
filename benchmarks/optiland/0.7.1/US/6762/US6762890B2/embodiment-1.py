"""Camera lens, 4 elements, 5.42 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.27  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.00139, -0.00362483, 0.000220423, -9.17025e-06, -6.78491e-07),
    9: (0.16478, 0.00267298, -3.51457e-05, 2.79867e-05, -7.5927e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (10.114, 2.5, 1.5434),  # 1
    (2.922, 3.771, None),
    (INF, 0.8, None),
    (5.195, 2.0, 1.8064),
    (-8.306, 1.608, None),  # 5
    (-3.267, 0.6, 1.855),
    (11.887, 0.203, None),
    (10.733, 2.0, 1.7469),
    (-3.72, 4.436, None),
    (INF, 1.3, 1.5168),  # 10
    (INF, -0.002082, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6762890B2/embodiment-1")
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
