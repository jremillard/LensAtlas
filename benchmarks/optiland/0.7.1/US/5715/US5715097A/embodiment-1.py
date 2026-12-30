"""Zoom lens, 8 elements, 25.5 to 48.8 mm, f/4.06 to 5.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d8, d17
    1: (24.20021, 3.35776, 46.65558),
    2: (10.94129, 3.35776, 56.04545),
    3: (0.87697, 3.35776, 69.68549),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.4557, -7.3809e-10, 3.5998e-14, -4.7697e-12, 1.85e-14),
}  # fmt: skip


def rows(d6, d8, d17):
    """Surfaces 1 to 17: radius, thickness, index."""
    return [
        (66.9735, 2.6507, 1.6968),  # 1
        (15.0529, 5.85, None),
        (41.9348, 2.3412, 1.79668),
        (26.3468, 4.4493, None),
        (24.9776, 4.0233, 1.73037),  # 5
        (50.5858, d6, None),
        (131.4301, 2.1985, 1.49782),
        (-42.6883, d8, None),
        (INF, 0.1, None),
        (19.3105, 4.0693, 1.54813),  # 10
        (-56.2649, 0.9, None),
        (-27.209, 7.2, 1.75692),
        (25.3419, 1.75, None),
        (-62.4093, 2.7159, 1.59318),
        (-18.0725, 0.7, None),  # 15
        (-49.1938, 2.0333, 1.49782),
        (-26.6507, d17, None),  # 17
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5715097A/embodiment-1")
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
