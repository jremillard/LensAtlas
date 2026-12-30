"""Video zoom lens, 11 elements, 3.53 to 66.91 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.18  # no value depends on it

POSITIONS = {  # d5, d10, d15, d17, d23
    1: (0.53, 23.27, 7.13, 0.9, 5.249),
    2: (22.43, 1.37, 4.92, 3.12, 5.249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-4.4416153, -0.0001038364, -2.256424e-07, 3.901273e-09, 1.918931e-13),
}  # fmt: skip


def rows(d5, d10, d15, d17, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (54.192, 0.95, 1.93603),  # 1
        (29.137, 5.32, 1.72258),
        (-590.325, 0.11, None),
        (28.051, 3.4, 1.81803),
        (71.739, d5, None),  # 5
        (93.501, 0.66, 1.82161),
        (7.791, 2.89, None),
        (-10.585, 0.64, 1.76494),
        (6.33, 2.88, 1.82037),
        (120.325, d10, None),  # 10
        (INF, 1.38, None),
        (22.6778, 2.76, 1.61044),
        (-12.447, 0.41, None),
        (-12.089, 0.95, 1.86765),
        (-17.934, d15, None),  # 15
        (18.955, 2.38, 1.58865),
        (-30.836, d17, None),
        (16.815, 0.85, 1.81297),
        (6.828, 0.64, None),
        (12.861, 2.08, 1.47206),  # 20
        (-12.861, 1.0, None),
        (INF, 3.7, 1.51633),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5694252A/example-2")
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
out["focal_length_wide"] = focal_length(lens)
print(json.dumps(out))
