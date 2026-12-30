"""Zoom lens, 8 elements, 4.64 to 13.22 mm, f/2.86 to 5.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.23  # no value depends on it

POSITIONS = {  # d6, d9, d14, d16
    1: (1.69, 8.35, 3.68, 1.46),
    2: (3.37, 3.52, 7.21, 1.09),
    3: (1.35, 0.65, 12.18, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -0.0004547, -3.376e-05, 4.452e-06, 0.0),
    6: (0.0, -0.0005511, -2.839e-05, 4.804e-06, -1.811e-08),
    10: (0.0, -0.001376, 4.993e-05, -1.543e-05, -1.896e-08),
    11: (0.0, 0.0006461, 8.033e-05, -2.555e-05, 1.083e-06),
    15: (0.0, -0.0002554, 0.0, 0.0, 0.0),
    16: (0.0, 0.005053, 5.839e-05, -1.728e-05, 1.842e-06),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, index."""
    return [
        (INF, 0.55, 1.847),  # 1
        (9.421, 1.44, None),
        (INF, 6.7, 1.834),
        (INF, 0.4, None),
        (88.969, 1.17, 1.607),  # 5
        (-15.422, d6, None),
        (-9.582, 0.5, 1.53),
        (6.819, 1.22, 1.607),
        (57.78, d9, None),
        (4.316, 1.65, 1.583),  # 10
        (-10.986, 0.5, None),
        (5.324, 1.58, 1.689),
        (-4.609, 0.6, 1.847),
        (2.733, d14, None),
        (-10.395, 1.71, 1.53),  # 15
        (-3.695, d16, None),
        (INF, 0.5, 1.517),
        (INF, 0.8, None),  # 18
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8098301B2/embodiment-3")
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
