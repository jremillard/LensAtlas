"""Zoom lens, 11 elements, 6.55 to 60.1 mm, f/3.6 to 3.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.33  # no value depends on it

POSITIONS = {  # d5, d11, d19, d22, d26
    1: (1.02022, 15.97509, 8.08567, 3.99302, 2.372382),
    2: (12.1726, 4.82271, 2.30237, 9.77632, 2.372462),
    3: (15.26469, 1.73062, 9.98218, 2.09651, 2.372268),
}

ASPHERES = {  # surface: K, A4, A6
    4: (-0.5, 3.6484e-06, 0.0),
    7: (-1.8591, 0.001935, -2.5804e-05),
    13: (-0.4481, -0.00030333, 0.0),
    22: (-100.0, -0.00025643, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d26):
    """Surfaces 1 to 26: radius, thickness, index."""
    return [
        (25.7235, 1.4, 1.92286),  # 1
        (20.6571, 5.9, 1.4565),
        (212.5954, 0.1, None),
        (17.1979, 5.3, 1.45457),
        (321.2332, d5, None),  # 5
        (-50.6548, 1.0, 1.85135),
        (4.2633, 2.2, None),
        (-92.431, 1.0, 1.883),
        (23.5051, 0.6, None),
        (11.8678, 1.5, 1.94595),  # 10
        (55.8154, d11, None),
        (INF, 0.3, None),
        (5.5193, 2.1, 1.51428),
        (-37.8518, 0.9, None),
        (49.7862, 1.0, 1.83481),  # 15
        (6.0285, 0.5, None),
        (12.6257, 1.8, 1.456),
        (-11.7685, 0.0, None),
        (INF, d19, None),
        (9.8698, 1.0, 2.00069),  # 20
        (6.7108, 2.6, 1.45559),
        (-51.2524, d22, None),
        (INF, 0.9, 1.54437),
        (INF, 0.5, None),
        (INF, 0.5, 1.5168),  # 25
        (INF, d26, None),  # 26
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8040615B2/example-2")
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
