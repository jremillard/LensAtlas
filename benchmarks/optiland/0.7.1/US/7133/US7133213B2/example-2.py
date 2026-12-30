"""Zoom lens, 16 elements, 18.5 to 67.9 mm, f/3.6 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.93  # no value depends on it

POSITIONS = {  # d5, d14, d19, d23, d29
    1: (3.1, 16.22, 1.37, 10.48, 37.999513),
    2: (16.19, 8.31, 6.84, 5.0, 43.487987),
    3: (31.44, 3.1, 10.52, 1.33, 47.154416),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.8114, 2.9226e-05, -9.0028e-08, 4.1328e-10, -6.8112e-13),
}  # fmt: skip


def rows(d5, d14, d19, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (124.3307, 1.8, 1.84666),  # 1
        (61.2506, 6.6, 1.6516),
        (11530.491, 0.1, None),
        (42.3132, 5.3, 1.713),
        (88.1999, d5, None),  # 5
        (178.2199, 0.08, 1.55389),
        (70.7402, 1.2, 1.804),
        (11.8297, 5.5, None),
        (-25.0152, 0.8, 1.804),
        (62.6799, 0.4, None),  # 10
        (34.6949, 4.0, 1.79504),
        (-21.9095, 1.0, None),
        (-16.9368, 0.9, 1.804),
        (-37.172, d14, None),
        (88.6663, 1.0, 1.8044),  # 15
        (16.5942, 3.2, 1.49782),
        (-39.9382, 0.1, None),
        (19.4599, 3.1, 1.48749),
        (-46.1789, d19, None),
        (-68.6139, 2.4, 1.84666),  # 20
        (-18.655, 0.25, None),
        (-16.8011, 1.0, 1.83481),
        (88.2943, d23, None),
        (-212.7464, 4.8, 1.49782),
        (-17.5848, 0.1, None),  # 25
        (58.1044, 4.4, 1.49782),
        (-30.0046, 1.2, None),
        (-19.6715, 1.1, 1.80518),
        (-48.4471, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7133213B2/example-2")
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
