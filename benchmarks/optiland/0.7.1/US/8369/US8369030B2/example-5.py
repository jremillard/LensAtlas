"""Camera lens, 8 elements, 6 mm, f/1.81. Optiland 0.7.1.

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
    4: (-0.4, -0.000412565, -5.03316e-06, -3.48931e-07, 1.11294e-09, -3.615e-11, 2.1958e-14, 8.93836e-15, -1.95337e-15),
    14: (0.0, -0.000237812, 2.58524e-06, -1.51407e-07, 2.43679e-09, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.183, 1.2, 1.497),  # 1
    (7.211, 2.73, None),
    (17.166, 1.2, 1.51633),
    (5.1, 8.88, None),
    (19.824, 1.78, 1.804),  # 5
    (-40.598, 6.37, None),
    (INF, 3.62, None),
    (-42.485, 2.1, 1.497),
    (-6.923, 1.0, 1.69895),
    (-20.101, 0.2, None),  # 10
    (15.665, 1.0, 1.65412),
    (9.801, 3.2, 1.497),
    (-16.209, 0.5, None),
    (34.338, 1.5, 1.497),
    (-39.847, 9.02, None),  # 15
    (INF, 1.5, 1.5),
    (INF, 0.6, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8369030B2/example-5")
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
