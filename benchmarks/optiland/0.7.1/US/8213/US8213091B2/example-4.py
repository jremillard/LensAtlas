"""Projection zoom lens, 12 elements, 14.2 to 17.31 mm, f/1.65 to 1.73. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 12  # not given in the patent
EPD = 0.71  # no value depends on it

POSITIONS = {  # d10, d12, d16, d23, d27
    1: (17.02, 15.84, 3.69, 1.0, 0.004957633),
    2: (9.75, 20.5, 2.23, 5.07, -0.02556135),
    3: (2.17, 24.22, 1.5, 9.66, -0.06387998),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-9.74961, 4.098289e-05, -9.152886e-08, 1.894436e-10, -2.676731e-13, 2.413109e-16, -1.001205e-19),
    4: (-13.551552, 3.614807e-05, -5.867228e-08, 3.545471e-11, 1.064074e-13, -2.411602e-16, 1.354388e-19),
}  # fmt: skip


def rows(d10, d12, d16, d23, d27):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (INF, 2.0, 1.524),  # 1
        (INF, 2.0, None),
        (-35.384, 5.0, 1.491),
        (-37.719, 8.13, None),
        (-139.481, 1.8, 1.7174),  # 5
        (20.436, 7.85, None),
        (-53.671, 1.6, 1.4875),
        (57.748, 3.05, None),
        (48.114, 6.16, 1.7618),
        (-56.837, d10, None),  # 10
        (61.84, 2.93, 1.7859),
        (-4024.023, d12, None),
        (-20.663, 1.2, 1.5814),
        (-34.937, 0.3, None),
        (272.377, 2.84, 1.713),  # 15
        (-45.535, d16, None),
        (261.226, 1.2, 1.8467),
        (47.535, 2.42, None),
        (-49.194, 1.4, 1.8467),
        (46.982, 5.38, 1.497),  # 20
        (-31.696, 0.29, None),
        (122.918, 4.17, 1.8044),
        (-55.998, d23, None),
        (39.013, 5.17, 1.7432),
        (-315.245, 10.5, None),  # 25
        (INF, 24.1, 1.5163),
        (INF, d27, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8213091B2/example-4")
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
