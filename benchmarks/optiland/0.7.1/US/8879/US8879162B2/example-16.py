"""US8879162B2/example-16: zoom lens, 7 elements, 4.14 to 15.89 mm, f/2.94 to 6.43. Optiland 0.7.1.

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
    1: (4.14, 2.94, 11.82, 2.88, 2.18),
    2: (7.9, 4.08, 5.24, 7.45, 2.05),
    3: (15.89, 6.43, 1.37, 16.7, 2.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.41848e-03, -3.61224e-05, 2.59203e-07, 0.0),
    2: (-0.681, 1.11701e-03, 7.15746e-05, -6.98755e-07, 0.0),
    3: (0.0, -1.91054e-03, 0.0, 0.0, 0.0),
    4: (0.0, -1.8217e-03, -1.55989e-05, 5.32667e-07, -4.35573e-08),
    6: (-0.611, -4.86853e-04, -1.84631e-05, 6.8615e-06, 0.0),
    7: (0.0, 9.29477e-04, -3.869e-05, 8.80117e-06, 0.0),
    12: (0.0, 1.03184e-03, -1.29944e-05, 8.27632e-08, 1.355e-08),
    13: (0.0, 3.00631e-04, -7.68117e-05, 2.34649e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (-50.455, 0.3, (1.6779, 55.34)),  # 1
        (4.974, 1.75, None),
        (6.979, 1.45, (1.63493, 23.9)),
        (11.559, d4, None),
        (INF, 0.7, None),  # 5: stop
        (4.507, 1.64, (1.58313, 59.46)),
        (-11.278, 0.1, None),
        (6.745, 1.34, (1.58313, 59.38)),
        (-10.617, 0.4, (1.64769, 33.79)),
        (3.059, d10, None),  # 10
        (-30.0, 1.7, (1.5311, 55.91)),
        (-6.486, d12, None),
        (-20.0, 0.6, (1.5311, 55.91)),
        (-20.0, 0.35, None),
        (INF, 0.3, (1.51633, 64.14)),  # 15
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8879162B2/example-16")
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
