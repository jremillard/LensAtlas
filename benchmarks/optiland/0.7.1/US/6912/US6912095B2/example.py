"""Wide-angle projection lens, 12 lenses, f = 13.4 mm, F/2.4, with two thin plastic aspheres on glass. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.67  # no value depends on it

POSITIONS = {  # d8, d10
    1: (18.429, 6.199),
    2: (18.347, 6.281),
    3: (18.307, 6.321),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (1.1739, 2.957e-05, -3.64453e-08, 9.10168e-11, 1.01999e-14),
    6: (-1105.275, -1.17552e-05, 2.15535e-08, 1.83186e-10, -3.50046e-13),
}  # fmt: skip


def rows(d8, d10):
    """Surfaces 1 to 27: radius, thickness, index."""
    return [
        (39.5211, 5.664, 1.804),  # 1
        (47.07, 0.6616, None),
        (59.1362, 0.2, 1.5146),
        (30.4529, 1.5209, 1.51742),
        (16.5258, 8.1014, None),  # 5
        (187.1679, 0.2, 1.5146),
        (1047.1801, 1.1993, 1.713),
        (14.8704, d8, None),
        (39.9719, 3.2336, 1.8061),
        (-114.933, d10, None),  # 10
        (452.0191, 4.8946, 1.497),
        (-57.5905, 1.6964, None),
        (INF, 11.3574, None),
        (68.0072, 0.9985, 1.713),
        (32.8066, 0.9374, None),  # 15
        (107.005, 6.6125, 1.497),
        (-13.4368, 1.6621, 1.8061),
        (57.7852, 5.8242, 1.497),
        (-24.8108, 0.2775, None),
        (81.2117, 5.975, 1.497),  # 20
        (-34.873, 0.1977, None),
        (33.1853, 5.727, 1.497),
        (-375.9139, 5.0, None),
        (INF, 25.0, 1.51633),
        (INF, 2.0, None),  # 25
        (INF, 3.0, 1.48606),
        (INF, 0.4364162, None),  # 27
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6912095B2/example")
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
