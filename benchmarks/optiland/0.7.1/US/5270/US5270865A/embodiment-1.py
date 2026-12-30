"""Zoom lens, 10 elements, 36.005 to 102.03 mm, f/3.42 to 5.84. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14, d17
    1: (21.9, 4.82, 13.613, 7.087515),
    2: (8.181, 8.303, 10.13, 17.56873),
    3: (0.8, 11.395, 7.038, 33.8099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.331628, -1.597494e-05, -4.719732e-08, -1.09883e-10, 4.774242e-13),
    17: (3.122429, -2.393576e-06, 3.985625e-08, -1.896888e-10, 9.84618e-13),
}  # fmt: skip


def rows(d3, d10, d14, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (-57.573, 1.2, 1.755),  # 1
        (30.153, 3.448, 1.84666),
        (76.756, d3, None),
        (20.708, 4.998, 1.60738),
        (-237.431, 0.1, None),  # 5
        (30.143, 3.237, 1.62374),
        (-293.787, 0.607, None),
        (-151.722, 0.8, 1.84666),
        (19.892, 4.944, 1.56732),
        (-51.415, d10, None),  # 10
        (INF, 1.678, None),
        (-28.975, 2.204, 1.834),
        (17.105, 3.428, 1.64769),
        (-19.784, d14, None),
        (-12.538, 1.2, 1.755),  # 15
        (-123.793, 4.155, 1.84666),
        (-34.084, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5270865A/embodiment-1")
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
