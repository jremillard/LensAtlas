"""USRE39899E/example-6: zoom lens, 8 elements, 2.478 to 7.162 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d7, d8, d13, d15; F/4 is assumed, no result depends on it
    1: (2.478, 4.0, 0.38, 6.07, 3.25, 1.3, 2.826414),
    2: (4.226, 4.0, 3.62, 2.83, 2.05, 1.88, 3.429516),
    3: (7.162, 4.0, 5.92, 0.56, 0.56, 2.14, 4.651508),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -8.83776e-04, -1.79814e-04, 6.59986e-05, -8.05802e-06, 5.90942e-08),
    14: (0.0, -1.88373e-03, -1.31653e-04, 3.07847e-04, 3.3087e-04, 1.81422e-05),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (13.758, 1.55, (1.48749, 70.23)),  # 1
        (INF, d2, None),
        (8.156, 0.47, (1.84666, 23.78)),
        (3.02, 2.04, None),
        (-10.317, 0.38, (1.48749, 70.23)),  # 5
        (3.905, 1.69, (1.84666, 23.78)),
        (15.206, d7, None),
        (INF, d8, None),  # 8: stop
        (6.594, 1.28, (1.58913, 61.3)),
        (-13.376, 0.08, None),  # 10
        (3.521, 1.63, (1.7725, 49.6)),
        (32.979, 0.34, (1.84666, 23.78)),
        (2.478, d13, None),
        (5.082, 1.23, (1.58913, 61.3)),
        (-11.553, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE39899E/example-6")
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
