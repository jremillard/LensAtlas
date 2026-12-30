"""Zoom lens, 12 elements, 1 to 10 mm, f/2.8 to 3.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d12, d16, d18, d23
    1: (0.2415, 3.689, 1.0606, 1.2686, 0.4181205),
    2: (2.7414, 1.1891, 0.3786, 1.9506, 0.4183362),
    3: (3.5078, 0.4227, 1.0205, 1.3087, 0.4182788),
}

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 0.00401, 0.01039),
    18: (0.0, 0.02258, 0.001981),
}  # fmt: skip


def rows(d7, d12, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (18.0269, 0.2559, 1.7552),  # 1
        (5.6609, 1.1602, 1.5168),
        (-49.6756, 0.0453, None),
        (5.3331, 0.8333, 1.5168),
        (45.2429, 0.0453, None),  # 5
        (4.6054, 0.6006, 1.5168),
        (10.8285, d7, None),
        (5.5912, 0.1811, 1.835),
        (1.3122, 0.5855, None),
        (-1.6928, 0.1359, 1.7859),  # 10
        (1.3974, 0.4664, 1.84666),
        (-10.4179, d12, None),
        (INF, 0.3019, None),
        (2.7424, 0.5637, 1.58913),
        (-1.2558, 0.2717, 1.834),  # 15
        (-4.8511, d16, None),
        (7.3418, 0.6198, 1.58913),
        (-2.6349, d18, None),
        (INF, 0.1811, 1.62004),
        (0.9057, 0.6793, 1.62041),  # 20
        (INF, 0.3, None),
        (INF, 0.5865, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6157493A/embodiment-2")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
