"""US10031322B2/example-10: zoom lens, 10 elements, 5.869 to 17.396 mm, f/2.43 to 4.5. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d9, d13, d20
    1: (5.86879, 2.434, 17.88781, 1.2, 3.14136),
    2: (9.99877, 3.214, 8.41716, 6.81663, 7.01231),
    3: (17.39648, 4.5, 2.0, 3.5, 16.74709),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -8.058e-05, 7.6927e-07, -2.7173e-08),
    14: (0.0, -1.1033e-04, -1.4285e-08, -1.8629e-08),
    21: (0.0, -8.5891e-04, 1.0215e-05, -3.2143e-07),
}  # fmt: skip


def rows(d9, d13, d20):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (24.8917, 1.0, (1.741, 52.64)),  # 1
        (8.0792, 2.376, None),
        (INF, 5.24, (1.804, 46.57)),
        (INF, 5.0006, (1.804, 46.57)),
        (INF, 0.2922, None),  # 5
        (300.0, 1.0, (1.7432, 49.34)),
        (14.5213, 0.1, None),
        (14.5896, 1.7517, (1.84666, 23.78)),
        (64.9869, d9, None),
        (INF, 0.6, None),  # 10: stop
        (33.4595, 1.8985, (1.618, 63.33)),
        (-11.1499, 0.7, (1.80518, 25.42)),
        (-20.0542, d13, None),
        (10.2987, 2.0299, (1.48749, 70.23)),
        (18890.0, 0.1, None),  # 15
        (19.8062, 4.5045, (1.84666, 23.78)),
        (9.7836, 0.2, None),
        (11.2175, 1.7598, (1.72916, 54.68)),
        (-51.5183, 0.7, (1.53172, 48.84)),
        (5.543, d20, None),  # 20
        (-23.0137, 1.9685, (1.58913, 61.14)),
        (-7.0933, 1.0, None),
        (INF, 1.5, (1.51633, 64.14)),
        (INF, 1.44, (1.54771, 62.84)),
        (INF, 0.8, None),  # 25
        (INF, 0.8, (1.51633, 64.14)),
        (INF, 1.0106, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10031322B2/example-10")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
