"""Scanner reading lens, 6 elements, 43 mm, f/3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.014692, 5.41435e-08, 1.3438e-09, 2.26825e-10, -5.76743e-13),
    5: (0.054226, 1.13197e-05, 4.32462e-08, 8.48211e-10, -6.32821e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (18.938, 7.512, 1.816),  # 1
    (90.981, 2.975, 1.84666),
    (39.535, 0.1, None),
    (17.819, 2.734, 1.84666),
    (11.44, 9.947, None),  # 5
    (-8.743, 2.043, 1.84666),
    (-11.192, 0.1, None),
    (-110.116, 2.322, 1.84666),
    (121.095, 5.382, 1.816),
    (-20.874, 26.639, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.026313, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-46")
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
