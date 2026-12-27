"""US8218247B2/embodiment-3: zoom lens, 6 elements, 4.41 to 20.76 mm, f/2.91 to 6.04. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.41, 2.91, 17.281, 2.7, 3.078),
    2: (9.57, 4.26, 6.513, 8.898, 2.499),
    3: (20.76, 6.04, 1.3, 20.45, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.822e-04, 1.4656e-05, -2.7765e-07, 1.9302e-09),
    2: (0.0, -4.4475e-04, -9.8666e-06, 5.0452e-07, -1.6057e-08),
    3: (0.0, 9.0171e-05, -1.1311e-05, 2.0741e-07, 0.0),
    6: (0.70493, -1.5239e-03, -2.2633e-05, -6.7622e-06, 3.9616e-07),
    7: (-20.0, 1.8609e-04, 1.6987e-05, -6.0053e-06, 7.2228e-07),
    11: (-20.006, 4.6835e-04, -2.8527e-05, 1.9644e-06, 2.245e-08),
    12: (3.4419, 1.4612e-03, -1.9691e-05, -4.993e-07, 1.5129e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (143.068, 1.05, (1.85135, 40.1)),  # 1
        (6.195, 1.78, None),
        (9.0533, 1.6, (2.00178, 19.3)),
        (14.8385, d4, None),
        (INF, 0.5, None),  # 5: stop
        (5.286, 1.85, (1.62263, 58.16)),
        (-20.807, 0.15, None),
        (10.464, 1.6, (1.816, 46.57)),
        (-8.772, 0.45, (1.68893, 31.16)),
        (3.502, d10, None),  # 10
        (83.694, 1.65, (1.5311, 56)),
        (-10.606, d12, None),
        (INF, 0.3, (1.5168, 41.98)),
        (INF, 0.72, None),
        (INF, 0.5, (1.56883, 56.04)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8218247B2/embodiment-3")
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
