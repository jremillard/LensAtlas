"""Zoom telescope, angular magnification 5 to 10. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d12, d19
    1: (22.71, 11.17, 10.08, 13.5),
    2: (45.15, 2.21, 19.04, 11.0),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.0, 0.0003761, -4.312e-07),
}  # fmt: skip


def rows(d3, d10, d12, d19):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (47.161, 4.0, 1.51823),  # 1
        (-48.935, 1.5, 1.60342),
        (705.736, d3, None),
        (INF, 34.0, 1.56883),
        (INF, 3.2, None),  # 5
        (INF, 30.0, 1.56883),
        (INF, 0.8, None),
        (13.39, 4.13, 1.60311),
        (-27.696, 1.0, 1.62004),
        (39.075, d10, None),  # 10
        (-8.788, 1.2, 1.49176),
        (83.392, d12, None),
        (34.822, 3.7, 1.6968),
        (-25.282, 0.3, None),
        (78.167, 1.2, 1.78472),  # 15
        (10.122, 6.0, 1.58913),
        (-25.777, 0.3, None),
        (19.414, 3.2, 1.6968),
        (-398.607, d19, None),
        (INF, 0.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6577449B1/embodiment-2")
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
    lens.fields.add(y=1)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def angular_magnification(lens):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    _, u = lens.paraxial.chief_ray()
    return abs(value(u[-2]) / value(u[0]))


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
print(json.dumps(out))
