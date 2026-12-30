"""Zoom lens, 16 elements, 29 to 68 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d17, d23, d29
    1: (46.14, 2.07, 15.33, 39.751787),
    2: (14.01, 13.22, 7.91, 47.160729),
    3: (2.99, 22.45, 1.9, 53.169791),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-0.1, 2.4797e-06, 4.0385e-10, 1.4228e-12, -1.6641e-16),
}  # fmt: skip


def rows(d9, d17, d23, d29):
    """Surfaces 1 to 29: radius, thickness, index."""
    return [
        (946.38, 2.1, 1.76182),  # 1
        (-2025.124, 0.2, None),
        (214.692, 2.0, 1.7725),
        (31.143, 0.13, 1.5201),
        (28.252, 9.9, None),  # 5
        (372.981, 2.0, 1.72916),
        (56.775, 0.2, None),
        (44.072, 5.1, 1.84666),
        (109.751, d9, None),
        (885.049, 6.0, 1.7725),  # 10
        (-37.012, 1.5, 1.68893),
        (-221.807, 0.2, None),
        (37.338, 1.7, 1.80518),
        (23.961, 8.1, 1.48749),
        (131.953, 0.7, None),  # 15
        (44.859, 4.8, 1.7725),
        (349.468, d17, None),
        (INF, 1.53, None),
        (-3313.133, 3.3, 1.84666),
        (-41.282, 1.5, 1.7432),  # 20
        (64.841, 3.2, None),
        (-35.818, 1.6, 1.8061),
        (-58.767, d23, None),
        (-118.103, 4.7, 1.5924),
        (-27.071, 0.1, None),  # 25
        (61.274, 5.0, 1.5924),
        (-96.714, 2.5, None),
        (-28.769, 1.5, 1.76182),
        (-98.46, d29, None),  # 29
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5568323A/embodiment-4")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
