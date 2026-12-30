"""Wide-angle lens, 10 elements, 1.308 mm, f/1.97708. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.065  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-1.13272, 0.00128145, -4.94678e-05, 6.60284e-07, -2.97937e-09, 0.0),
    4: (-0.82362, 0.00381367, 0.000182307, 1.31899e-08, -1.24802e-06, 0.0),
    5: (-10.0, -0.00503432, -5.61504e-06, 8.77802e-06, 1.89102e-07, -2.18462e-08),
    6: (-1.07822, -0.0082511, 0.000282644, 0.000112986, -6.32666e-06, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (21.8119, 1.4, 1.91082),  # 1
    (9.9492, 2.016, None),
    (8.5911, 2.0666, 1.5441),
    (2.4445, 4.4261, None),
    (5.702, 1.3, 1.5441),  # 5
    (1.8005, 1.6351, None),
    (14.3555, 1.1967, 1.94595),
    (-9.6706, 1.553, None),
    (INF, 0.459, None),
    (21.1574, 1.5, 1.94595),  # 10
    (4.0009, 0.01, 1.56732),
    (4.0009, 1.3318, 1.713),
    (-5.5816, 0.3526, None),
    (9.9063, 0.8, 1.94595),
    (5.6086, 0.2982, None),  # 15
    (6.4876, 1.544, 1.59282),
    (-12.9374, 0.3099, None),
    (5.9789, 1.5042, 1.59282),
    (127.9672, 1.947, None),
    (INF, 0.8, 1.5168),  # 20
    (INF, 0.010013, None),  # 21
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US9632290B2/example-3")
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
