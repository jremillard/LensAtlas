"""Camera lens, 20 elements, 397.04 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 15
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -6.15645e-13, 5.26879e-17, -4.74049e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (163.072, 13.1, 1.48749),  # 1
    (-1821.264, 3.5, None),
    (80.252, 12.99, 1.48749),
    (191.699, 0.2, 1.63387),
    (191.157, 0.0, 1001.0),  # 5
    (191.159, 0.2, 1.69534),
    (190.621, 46.46, None),
    (125.211, 3.2, 1.80518),
    (40.49, 9.9, 1.48749),
    (240.471, 0.5, None),  # 10
    (54.046, 8.7, 1.48749),
    (-491.637, 2.8, 1.883),
    (35.678, 7.0, 1.8081),
    (129.83, 11.77, None),
    (INF, 16.5, None),  # 15
    (398.589, 2.1, 1.8081),
    (-194.391, 0.85, 1.83481),
    (43.759, 29.55, None),
    (43.766, 1.0, 1.92286),
    (25.888, 5.0, 1.58144),  # 20
    (-84.479, 3.6, None),
    (-3124.458, 3.0, 1.8081),
    (-39.283, 0.9, 1.6968),
    (25.634, 4.56, None),
    (-53.532, 0.9, 1.755),  # 25
    (54.729, 3.3, None),
    (60.854, 7.27, 1.76182),
    (-20.797, 2.0, 1.92286),
    (-93.992, 0.2, None),
    (60.584, 7.3, 1.6668),  # 30
    (-29.698, 2.2, 1.92286),
    (-50.255, 33.07, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US10386617B2/example-4")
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
