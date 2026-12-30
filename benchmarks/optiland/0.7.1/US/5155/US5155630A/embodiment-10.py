"""Video lens, 8 elements, 9.25 to 70 mm, f/2.4 to 1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.46  # no value depends on it

POSITIONS = {  # d4, d8, d11, d14, d16
    1: (41.678, 3.0, 14.0, 7.0, 9.008856),
    2: (24.947, 19.821, 9.353, 11.647, 8.911065),
    3: (2.0, 42.768, 11.959, 9.041, 8.91103),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -0.00010698, 1.0683e-06, -4.2375e-08, 5.0598e-10, -2.9087e-12),
    10: (0.0, -2.7597e-05, 4.4716e-07, -9.8689e-09, 9.2844e-11, -3.2811e-13),
}  # fmt: skip


def rows(d4, d8, d11, d14, d16):
    """Surfaces 1 to 16: radius, thickness, index."""
    return [
        (44.739, 1.8, 1.84666),  # 1
        (26.058, 1.7, None),
        (27.829, 5.9, 1.7725),
        (-6754.929, d4, None),
        (-50.826, 1.2, 1.7725),  # 5
        (10.699, 2.8, None),
        (18.421, 3.4, 1.84666),
        (41.123, d8, None),
        (INF, 1.9, None),
        (150.929, 3.3, 1.7425),  # 10
        (-45.612, d11, None),
        (40.447, 1.7, 1.84666),
        (15.287, 5.7, 1.691),
        (-28.959, d14, None),
        (INF, 6.0, 1.5168),  # 15
        (INF, d16, None),  # 16
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5155630A/embodiment-10")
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
