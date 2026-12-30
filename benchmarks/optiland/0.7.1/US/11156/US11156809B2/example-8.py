"""Lens for one eye of a stereo endoscope, 11 elements, 2.001 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12
EPD = 0.1  # no value depends on it

POSITIONS = {  # object distance, d18, d20
    1: (32.0, 0.44, 1.59),
    2: (49.0, 0.91, 1.12),
    3: (75.0, 1.38, 0.65),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 0.00385858, -0.000144437),
    6: (0.0, 0.00010777, 0.0),
    10: (0.0, -0.0032392, -0.000127041),
    18: (0.0, 0.00233721, 0.000268218),
    20: (0.0, 0.00281925, -0.000442669),
}  # fmt: skip


def rows(d18, d20):
    """Surfaces 1 to 25: radius, thickness, index."""
    return [
        (INF, 0.54, 1.76823),  # 1
        (INF, 0.32, None),
        (INF, 0.54, 1.8061),
        (4.835, 0.75, None),
        (-2.906, 0.38, 1.7432),  # 5
        (8.364, 0.41, None),
        (11.998, 1.28, 1.90525),
        (-2.518, 0.3, 1.8061),
        (-21.745, 0.22, None),
        (13.248, 0.54, 1.883),  # 10
        (-7.12, 0.48, None),
        (INF, 0.59, None),
        (20.218, 0.38, 1.84666),
        (3.373, 1.29, 1.883),
        (-7.247, 0.43, None),  # 15
        (-30.128, 0.32, 1.84666),
        (2.567, 1.07, 1.883),
        (-12.528, d18, None),
        (-6.187, 0.4, 1.80625),
        (-5.035, d20, None),  # 20
        (8.595, 0.54, 1.883),
        (INF, 0.43, 1.51633),
        (INF, 0.02, 1.51),
        (INF, 0.43, 1.61061),
        (INF, 0.0, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11156809B2/example-8")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
