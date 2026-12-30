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
    4: (-0.010867, -9.32056e-07, -1.57828e-09, -2.40019e-10, -7.85481e-12),
    5: (0.008758, 2.70342e-06, 8.33841e-09, -1.18136e-09, -6.47271e-11),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (19.073, 7.226, 1.816),  # 1
    (112.217, 2.406, 1.83485),
    (35.559, 0.402, None),
    (14.608, 2.398, 1.847),
    (10.473, 10.205, None),  # 5
    (-8.552, 1.902, 1.847),
    (-10.868, 0.338, None),
    (-87.39, 2.107, 1.82891),
    (115.106, 5.435, 1.81847),
    (-20.569, 27.1, None),  # 10
    (INF, 0.7, 1.51633),
    (INF, 1.153654, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5311364A/example-78")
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
