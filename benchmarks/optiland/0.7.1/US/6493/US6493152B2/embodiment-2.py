"""Zoom projection lens, 18 elements, 0.8 to 1.1 mm, f/2.7 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 22  # not given in the patent
EPD = 0.04  # no value depends on it

POSITIONS = {  # d17, d21, d24, d26, d37
    1: (0.491, 1.14, 0.292, 0.277, 0.308413),
    2: (0.249, 0.755, 0.726, 0.47, 0.30381),
}


def rows(d17, d21, d24, d26, d37):
    """Surfaces 1 to 37: radius, thickness, index."""
    return [
        (6.449, 0.235, 1.72794),  # 1
        (-34.943, 0.041, None),
        (5.923, 0.167, 1.80811),
        (1.395, 0.468, None),
        (1.469, 0.203, 1.70442),  # 5
        (2.38, 0.423, None),
        (-2.023, 0.156, 1.83932),
        (-4.096, 0.031, None),
        (41.689, 0.267, 1.51825),
        (-1.348, 0.157, 1.81087),  # 10
        (-1.867, 0.031, None),
        (3.881, 0.203, 1.51872),
        (-3.881, 0.046, None),
        (6.608, 0.062, 1.51872),
        (0.96, 0.256, None),  # 15
        (-1.249, 0.053, 1.51872),
        (1.538, d17, None),
        (INF, 0.138, 1.77621),
        (-1.791, 0.006, None),
        (1.514, 0.103, 1.70557),  # 20
        (2.633, d21, None),
        (3.952, 0.041, 1.69417),
        (0.928, 0.127, 1.77621),
        (-3.463, d24, None),
        (1.295, 0.044, 1.81264),  # 25
        (0.863, d26, None),
        (-0.535, 0.059, 1.85504),
        (-1.359, 0.197, 1.71615),
        (-0.705, 0.006, None),
        (9.248, 0.177, 1.71615),  # 30
        (-1.753, 0.314, None),
        (2.803, 0.132, 1.81264),
        (-22.951, 0.0, None),
        (INF, 0.719, 1.51825),
        (INF, 0.084, None),  # 35
        (INF, 0.094, 1.51825),
        (INF, d37, None),  # 37
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6493152B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
print(json.dumps(out))
