"""Zoom lens, 6 elements, 1 to 3.45 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.05  # no value depends on it

POSITIONS = {  # d4, d10, d14
    1: (1.353, 0.6, 0.1494),
    2: (0.044, 2.965, 0.1494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.002612, 0.1111, -0.09294, 0.04544, 9.413e-05),
    2: (-0.6549, 0.1071, 0.4717, -0.9638, 0.9812),
    6: (-0.1609, 0.05526, 0.6208, 1.867, 3.042),
    7: (-0.002083, 0.7986, 1.26, 8.837, 25.21),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-4.0105, 0.1282, 1.5084),  # 1
        (0.7301, 0.3554, None),
        (1.1952, 0.2, 1.845),
        (1.7611, d4, None),
        (INF, 0.0233, None),  # 5
        (0.701, 0.5308, 1.5084),
        (-2.6552, 0.0233, None),
        (2.1641, 0.3679, 1.8221),
        (-0.8567, 0.2289, 1.845),
        (0.7858, d10, None),  # 10
        (2.9886, 0.3824, 1.845),
        (-3.555, 0.2051, None),
        (INF, 0.1026, 1.5168),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7006300B2/embodiment-3")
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
print(json.dumps(out))
