"""Zoom lens, 6 elements, 39.33 to 101.33 mm, f/4.66 to 9.21. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12
    1: (16.94933, 7.020862),
    2: (8.17692, 28.123042),
    3: (2.7119, 61.992799),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.1622, -0.0001409, 2.0682e-08, 1.5115e-09, -1.831e-12),
    4: (0.0, -0.00010563, 4.4081e-07, 0.0, 0.0),
    9: (0.0, 3.8031e-05, 2.5861e-07, 4.2503e-10, 4.2809e-12),
}  # fmt: skip


def rows(d8, d12):
    """Surfaces 1 to 12: radius, thickness, index."""
    return [
        (218.6092, 1.5, 1.717),  # 1
        (83.7186, 0.4281, None),
        (47.3604, 2.0, 1.49241),
        (37.8779, 5.4639, None),
        (36.5431, 2.3818, 1.78472),  # 5
        (18.6773, 7.6635, 1.5725),
        (-20.3218, 1.0, None),
        (INF, d8, None),
        (-238.1067, 3.6, 1.60342),
        (-37.3898, 4.7899, None),  # 10
        (-11.5102, 1.6, 1.64),
        (-180.3267, d12, None),  # 12
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5808812A/embodiment-5")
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
