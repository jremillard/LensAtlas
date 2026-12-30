"""Wide-angle lens, 3 elements, 0.49 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.024  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.01406, -1.83394, 0.630877, 0.56459, -0.325075),
    2: (-1.55442, 14.3979, -84.692, 99.5818, 237.775),
    3: (-1.55535, -0.101493, -33.6028, 364.894, -1762.15),
    4: (-1.0, -1.38393, -3.73923, 26.9847, -58.9204),
    6: (-1.0, -6.68776, 210.508, -10300.3, 111129.0),
    7: (-0.768295, -0.249916, 20.2411, -165.42, 89.0514),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (0.34159, 0.265, 1.583),  # 1
    (0.14609, 0.654, None),
    (0.85356, 0.397, 1.634),
    (-0.98035, 0.056, None),
    (INF, 0.115, None),  # 5
    (-1.4729, 0.463, 1.544),
    (-0.39848, 0.2, None),
    (INF, 0.3, 1.517),
    (INF, 0.185, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8437091B2/example-9")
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
