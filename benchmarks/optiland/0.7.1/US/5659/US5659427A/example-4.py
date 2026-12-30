"""Camera finder eyepiece with adjustable focus, 4 elements, 67.097 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.603, 0.28),
    2: (2.866, 1.017),
    3: (0.69, 3.193),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -4.0706e-06, -1.5046e-08, -5.3401e-13),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 10: radius, thickness, index."""
    return [
        (109.8589, 80.087, 1.5254),  # 1
        (INF, 1.5, None),
        (-41.6869, 1.266, 1.72825),
        (76.7085, d4, None),
        (81.6048, 2.766, 1.713),  # 5
        (-71.5895, 0.434, None),
        (48.7911, 2.304, 1.713),
        (-161.8529, d8, None),
        (INF, 0.848, 1.51633),
        (INF, 18.0, None),  # 10
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5659427A/example-4")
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
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["diopters_1"] = None  # this program cannot calculate it
out["diopters_2"] = None  # this program cannot calculate it
out["diopters_3"] = None  # this program cannot calculate it
print(json.dumps(out))
