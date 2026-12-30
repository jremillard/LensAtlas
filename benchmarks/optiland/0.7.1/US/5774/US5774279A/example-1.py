"""Camera lens, 4 elements, 4.4 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.537, 0.0003842, 0.00019894, -3.994e-06, -5.5331e-07, 8.6849e-08),
    7: (-2.347, 0.0004072, -2.0387e-07, -6.1365e-06, 2.4965e-06, -1.3595e-07),
    9: (-8.0636, -0.00024983, 3.1886e-05, -1.7697e-05, 3.2666e-06, -1.9698e-07),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (16.473, 1.17, 1.492),  # 1
    (3.337, 8.42, None),
    (INF, 1.0, 1.492),
    (INF, 3.6, None),
    (14.526, 1.5, 1.72916),  # 5
    (-10.93, 1.0, None),
    (10.0, 3.0, 1.492),
    (-3.2, 1.2, 1.583),
    (200.0, 1.0, None),
    (INF, 2.8, 1.51633),  # 10
    (INF, 3.806299, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5774279A/example-1")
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
