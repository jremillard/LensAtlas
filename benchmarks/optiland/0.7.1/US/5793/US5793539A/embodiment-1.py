"""Endoscope objective, 24 elements, 1 mm, f/19.131. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 1.4239, -3.5843),
    43: (0.0, 0.058421, 1.0833e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.1118, 1.769),  # 1
    (INF, 0.0319, None),
    (2.6462, 0.2077, 1.78472),
    (INF, 0.0639, 1.58144),
    (0.1917, 0.1278, None),  # 5
    (INF, 0.4095, 1.8061),
    (INF, 1.0857, 1.8061),
    (-0.6903, 0.0479, None),
    (1.3246, 0.4792, 1.60311),
    (-0.5042, 0.1597, 1.84666),  # 10
    (-2.2115, 0.4521, None),
    (-0.4345, 0.1597, 1.58144),
    (INF, 0.3674, 1.60311),
    (-0.6363, 1.1182, None),
    (3.0238, 6.9808, 1.62004),  # 15
    (INF, 0.4121, None),
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),
    (-4.0382, 0.2875, None),
    (INF, 6.9808, 1.62004),  # 20
    (-3.0238, 1.278, None),
    (3.0238, 6.9808, 1.62004),
    (INF, 0.4121, None),
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),  # 25
    (-4.0382, 0.2875, None),
    (INF, 6.9808, 1.62004),
    (-3.0238, 1.278, None),
    (3.0238, 6.9808, 1.62004),
    (INF, 0.4121, None),  # 30
    (2.2567, 0.1597, 1.8061),
    (1.031, 0.4792, 1.6516),
    (-4.0382, 0.2875, None),
    (INF, 6.9808, 1.62004),
    (-2.2567, 3.1214, None),  # 35
    (3.3895, 0.1438, 1.78472),
    (1.3059, 0.4153, 1.66672),
    (-3.0026, 0.5415, None),
    (INF, 0.4792, 1.7682),
    (INF, 0.5112, None),  # 40
    (INF, 1.154, 1.7682),
    (INF, 0.1597, 1.51633),
    (INF, 0.0, None),
    (INF, 1.9968, None),
    (1.5974, 0.6663, 1.816),  # 45
    (6.9371, 0.4275, None),
    (-4.3812, 0.4639, 1.74077),
    (1.0667, 0.5329, None),
    (2.323, 0.5469, 1.67003),
    (-4.1071, 0.7987, None),  # 50
    (INF, 0.1597, 1.51633),
    (INF, 2.222333, None),  # 52
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5793539A/embodiment-1")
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
