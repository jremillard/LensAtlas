"""Zoom lens, 8 elements, 36.45 to 101.996 mm, f/2.86 to 5.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d17
    1: (27.625, 7.119203),
    2: (10.847, 17.08239),
    3: (0.8, 33.75414),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.40389, -9.27802e-06, -8.57771e-08, 9.34554e-11, -2.70797e-12),
    16: (-0.73612, -1.81533e-05, 1.58156e-08, -5.26505e-10, 2.48946e-12),
}  # fmt: skip


def rows(d4, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-83.27, 0.8, 1.883),  # 1
        (35.36, 1.583, None),
        (38.701, 3.52, 1.84666),
        (238.279, d4, None),
        (19.134, 8.212, 1.50378),  # 5
        (-144.78, 1.709, None),
        (INF, 0.8, None),
        (27.612, 5.993, 1.54072),
        (-30.027, 0.1, None),
        (-29.479, 0.8, 1.84666),  # 10
        (70.64, 3.433, None),
        (INF, 12.701, None),
        (61.406, 7.707, 1.69895),
        (-14.007, 0.8, 1.883),
        (-206.074, 6.418, None),  # 15
        (-12.759, 0.8, 1.497),
        (-41.783, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5182673A/embodiment-8")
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
