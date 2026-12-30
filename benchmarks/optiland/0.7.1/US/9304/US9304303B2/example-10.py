"""Zoom lens, 12 elements, 4.11 to 140.28 mm, f/3.01 to 5.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d10, d17, d20, d22
    1: (1.027, 39.736, 6.292, 6.295, 2.50576),
    2: (23.596, 11.108, 6.678, 23.628, 2.514636),
    3: (45.275, 1.918, 15.559, 27.861, 2.486187),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -5.0672659e-05, -8.096314e-09, -6.4752836e-09, -8.1677878e-12),
    12: (0.0192, -4.1532358e-05, 2.1860484e-07, -1.4205445e-08, 2.2199007e-10),
    16: (0.0, 2.8338729e-05, -1.3228681e-05, 5.9833721e-07, -2.004057e-08),
    17: (0.0, 0.00018633951, -1.0061279e-05, 4.7437869e-07, -1.5522887e-08),
}  # fmt: skip


def rows(d5, d10, d17, d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (73.999, 1.413, 1.90366),  # 1
        (35.944, 4.685, 1.497),
        (-1956.105, 0.1, None),
        (36.812, 3.972, 1.62229),
        (272.976, d5, None),  # 5
        (-851.086, 0.6, 1.91082),
        (7.856, 6.249, None),
        (-30.245, 0.6, 1.883),
        (15.542, 2.266, 2.00272),
        (-101.708, d10, None),  # 10
        (INF, 1.15, None),
        (10.265, 3.28, 1.7433),
        (-32.346, 4.797, 1.834),
        (6.533, 2.51, 1.618),
        (201.541, 0.769, None),  # 15
        (39.369, 1.411, 1.53048),
        (160.826, d17, None),
        (17.301, 2.488, 1.57098),
        (-27.438, 1.0, 1.90366),
        (124.407, d20, None),  # 20
        (INF, 0.6, 1.5168),
        (INF, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9304303B2/example-10")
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
