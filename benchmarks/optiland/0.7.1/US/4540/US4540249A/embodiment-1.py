"""Zoom lens, 9 elements, 21.5 to 34.5 mm, f/3.5. Optiland 0.7.1.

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

POSITIONS = {  # d8, d19
    1: (22.84, 36.63),
    2: (0.84, 49.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.947e-05, 2.18e-08, 6.129e-11, 4.3e-13),
}  # fmt: skip


def rows(d8, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (84.542, 2.4, 1.79668),  # 1
        (19.41, 4.35, None),
        (29.211, 2.0, 1.49823),
        (23.432, 4.0, None),
        (50.77, 2.0, 1.79668),  # 5
        (22.769, 4.02, None),
        (31.521, 5.0, 1.72825),
        (422.7, d8, None),
        (83.264, 3.5, 1.67025),
        (-127.798, 1.0, None),  # 10
        (INF, 2.0, None),
        (22.5, 10.0, 1.48749),
        (-194.056, 6.0, None),
        (-24.176, 1.5, 1.79504),
        (35.085, 2.0, None),  # 15
        (-131.908, 3.5, 1.50137),
        (-16.629, 0.4, None),
        (67.766, 3.0, 1.5168),
        (-45.769, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4540249A/embodiment-1")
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
