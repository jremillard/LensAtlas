"""Zoom lens, 17 elements, 10.33 to 19.39 mm, f/4.08 to 4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.52  # no value depends on it

POSITIONS = {  # d9, d11, d12, d14, d29
    1: (3.98, 18.86, 3.18, 4.5, 3.86),
    2: (2.86, 6.19, 4.32, 3.36, 12.35),
    3: (1.1, 1.2, 4.18, 3.5, 20.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.61528e-06, -3.60704e-08, 5.97941e-11, -5.54186e-14, 2.90939e-17, -6.66932e-21),
    2: (-1.23054, 2.50795e-05, -3.04254e-08, -9.21626e-11, 3.40025e-13, -3.47266e-16, 9.28758e-20),
    22: (0.0, 2.19912e-05, -6.02422e-08, -9.31268e-10, 8.72477e-12, -1.88516e-14, 0.0),
    28: (0.0, 0.000168018, -1.88198e-06, 1.28345e-08, -9.7559e-11, 4.53596e-13, 0.0),
    29: (0.0, 0.000165677, -1.34196e-06, 4.55621e-09, -6.90232e-12, 1.71906e-14, 0.0),
}  # fmt: skip


def rows(d9, d11, d12, d14, d29):
    """Surfaces 1 to 31: radius, thickness, index."""
    return [
        (40.468, 3.0, 1.58313),  # 1
        (18.279, 10.33, None),
        (41.125, 1.23, 1.91082),
        (18.235, 7.5, None),
        (34.985, 1.15, 1.59282),  # 5
        (18.756, 9.56, None),
        (-34.618, 1.1, 1.43875),
        (29.346, 5.41, 1.883),
        (-90.407, d9, None),
        (-56.739, 1.0, 1.76385),  # 10
        (-112.66, d11, None),
        (INF, d12, None),
        (63.09, 1.59, 1.72047),
        (-227.32, d14, None),
        (21.699, 0.69, 1.8081),  # 15
        (10.106, 5.14, 1.673),
        (121.574, 0.7, None),
        (-51.133, 0.55, 1.883),
        (13.133, 2.71, 1.92286),
        (38.53, 0.35, None),  # 20
        (19.973, 5.25, 1.497),
        (-31.304, 0.15, None),
        (18.415, 0.64, 2.0509),
        (11.103, 8.58, 1.497),
        (-41.834, 0.35, None),  # 25
        (22.0, 0.9, 1.883),
        (16.493, 5.28, None),
        (-23.968, 1.9, 1.854),
        (-43.861, d29, None),
        (-345.096, 6.53, 1.497),  # 30
        (-35.363, 12.36, None),  # 31
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12754403B2/example-7")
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
