"""Zoom lens, 10 elements, 8.71 to 48.3 mm, f/2.89 to 3.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.44  # no value depends on it

POSITIONS = {  # d5, d10, d13, d18, d20
    1: (1.018, 19.0, 8.382, 17.047, 0.0002379957),
    2: (11.283, 8.735, 4.61, 20.819, -0.0001936518),
    3: (18.104, 1.913, 5.179, 20.25, 0.0005614138),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.3467969725, -3.506050826e-05, -4.251705791e-07, 2.094701593e-08, -4.742574727e-10),
    18: (-0.2486252932, 4.953224677e-05, -7.859310777e-07, 6.897117528e-09, -4.599956246e-10),
}  # fmt: skip


def rows(d5, d10, d13, d18, d20):
    """Surfaces 1 to 20: radius, thickness, index."""
    return [
        (63.7836, 1.5, 1.84666),  # 1
        (30.4741, 6.26378, 1.713),
        (-334.4146, 0.1, None),
        (24.5563, 4.48721, 1.56384),
        (73.185, d5, None),  # 5
        (INF, 1.0, 1.883),
        (8.6943, 4.28294, None),
        (-20.1897, 1.01, 1.48749),
        (10.7502, 2.80068, 1.84666),
        (41.0292, d10, None),  # 10
        (INF, 1.5, None),
        (17.3999, 2.13607, 1.5176),
        (-135.4775, d13, None),
        (13.7563, 1.8, 1.84666),
        (7.6818, 3.32979, 1.48749),  # 15
        (-24.1785, 1.24776, None),
        (-8.2249, 1.87795, 1.5176),
        (-7.7694, d18, None),
        (INF, 1.2, 1.5168),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6317272B1/embodiment-2")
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
out["total"] = None  # this program cannot calculate it
print(json.dumps(out))
