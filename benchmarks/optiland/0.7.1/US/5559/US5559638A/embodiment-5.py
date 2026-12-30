"""Camera lens, 10 elements, 28.46 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d11, d19
    1: (2.391, 1.972, 36.918934),
    2: (0.547, 0.548, 42.161455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, 2.7828e-05, 4.2208e-08, -6.7992e-11, -2.3513e-13),
}  # fmt: skip


def rows(d4, d11, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (53.6658, 2.2881, 1.816),  # 1
        (22.8214, 8.2817, None),
        (127.6934, 3.7946, 1.80518),
        (-202.067, d4, None),
        (98.0057, 1.7934, 1.60311),  # 5
        (26.4413, 6.8366, None),
        (-52.3455, 1.7939, 1.59551),
        (126.9261, 0.15, None),
        (35.2768, 7.0918, 1.83481),
        (-28.8419, 1.7931, 1.7552),  # 10
        (-69.9, d11, None),
        (25.8777, 2.9897, 1.7725),
        (37.6353, 6.6994, None),
        (INF, 6.2338, None),
        (-18.4109, 1.7953, 1.7552),  # 15
        (72.7063, 3.6366, 1.6779),
        (-42.7657, 0.9774, None),
        (-850.7289, 5.8926, 1.7725),
        (-22.0879, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5559638A/embodiment-5")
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
