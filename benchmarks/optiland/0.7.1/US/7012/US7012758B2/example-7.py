"""Wide-angle projection lens for a mirror chip, 10.44 mm, F/2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 1.56092e-06, -1.07252e-09, -5.3066e-12, 7.06521e-15),
    6: (-0.88586, -5.72028e-06, -9.47631e-09, -1.03887e-11, 1.03152e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (69.5246, 3.2, 1.6031),  # 1
    (35.86, 11.8319, None),
    (62.9462, 2.5, 1.713),
    (28.5592, 7.7743, None),
    (36.5579, 3.0, 1.5305),  # 5
    (16.26, 20.0, None),
    (INF, 57.0, 1.5168),
    (INF, 5.0, None),
    (147.4, 4.1188, 1.7859),
    (-141.423, 9.1913, None),  # 10
    (43.547, 2.8061, 1.834),
    (89.1265, 24.2016, None),
    (INF, 5.1237, None),
    (-50.4055, 1.0, 1.8061),
    (22.3286, 3.5343, 1.4875),  # 15
    (-34.0753, 14.1839, None),
    (111.468, 1.2, 1.8061),
    (44.3428, 7.3986, 1.4875),
    (-34.4194, 0.2, None),
    (32.8943, 6.704, 1.497),  # 20
    (-104.929, 4.8367, None),
    (INF, 24.0, 1.5168),
    (INF, 3.5, None),
    (INF, 3.0, 1.5085),
    (INF, 0.5, None),  # 25
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7012758B2/example-7")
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
