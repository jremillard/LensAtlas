"""Zoom lens, 13 elements, 4.33 to 20.79 mm, f/1.41 to 2.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d3, d11, d22, d24
    1: (0.3, 18.5, 1.29, 6.12),
    2: (6.8, 6.4, 3.14, 8.77),
    3: (15.73, 1.95, 10.89, 8.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.23081e-05, -9.36403e-07, -2.59551e-08, -1.67452e-09),
    7: (0.0, -0.000161371, 2.00053e-06, -1.86006e-07, 1.78281e-09),
    13: (0.0, -0.000106873, 8.6667e-07, -3.76373e-08, 1.09596e-09),
    14: (0.0, 0.000184878, -6.30759e-07, 3.67989e-08, 0.0),
    22: (0.0, -3.16628e-05, 3.28018e-07, -2.59225e-08, 0.0),
    23: (0.0, -3.63964e-05, 1.42219e-07, 2.20879e-09, 0.0),
}  # fmt: skip


def rows(d3, d11, d22, d24):
    """Surfaces 1 to 28: radius, thickness, index."""
    return [
        (25.351, 0.6, 1.94595),  # 1
        (20.0, 4.05, 1.7725),
        (126.326, d3, None),
        (48.078, 0.4, 1.883),
        (6.638, 4.92, None),  # 5
        (-17.274, 0.4, 1.7432),
        (60.049, 0.39, None),
        (-120.845, 1.33, 1.94595),
        (-32.157, 0.1, None),
        (23.594, 1.06, 1.94595),  # 10
        (42.083, d11, None),
        (INF, 0.1, None),
        (9.377, 2.52, 1.85135),
        (-75.696, 0.6, None),
        (10.511, 0.55, 2.00069),  # 15
        (7.38, 0.4, 1.92286),
        (6.633, 1.97, None),
        (-28.937, 0.4, 1.8081),
        (12.534, 2.79, 1.58913),
        (-12.932, 0.2, None),  # 20
        (-15.332, 1.02, 1.8061),
        (-11.942, d22, None),
        (11.827, 2.42, 1.497),
        (70.0, d24, None),
        (INF, 0.3, 1.51633),  # 25
        (INF, 0.5, None),
        (INF, 0.5, 1.51633),
        (INF, 0.5, None),  # 28
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9285570B2/example-10")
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
