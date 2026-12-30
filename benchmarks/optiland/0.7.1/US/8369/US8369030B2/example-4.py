"""Camera lens, 8 elements, 6 mm, f/1.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.3  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18
    4: (-0.4, -0.000408087, -9.12948e-06, -1.55692e-07, -3.07007e-09, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.000275989, 1.94315e-06, -1.43531e-07, 1.93052e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (29.553, 1.2, 1.497),  # 1
    (7.7, 2.03, None),
    (14.657, 1.2, 1.51633),
    (4.969, 9.79, None),
    (18.605, 1.78, 1.804),  # 5
    (-45.719, 6.16, None),
    (INF, 3.5, None),
    (300.0, 2.22, 1.497),
    (-7.249, 1.17, 1.69895),
    (-26.903, 0.2, None),  # 10
    (14.941, 1.0, 1.65412),
    (9.545, 2.92, 1.497),
    (-20.274, 2.8, None),
    (19.014, 1.5, 1.51633),
    (-2135.582, 6.82, None),  # 15
    (INF, 1.5, 1.5),
    (INF, 0.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-4")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
