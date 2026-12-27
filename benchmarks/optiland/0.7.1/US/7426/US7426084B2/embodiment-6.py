"""US7426084B2/embodiment-6: zoom lens, 9 elements, 5.76 to 32.97 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d2, d10, d16, d19, d21; F/4 is assumed, no result depends on it
    1: (5.76, 4.0, 0.8, 23.521, 2.799, 4.565, 1.112851),
    2: (13.76, 4.0, 9.5, 14.525, 13.046, 3.254, 1.066986),
    3: (32.97, 4.0, 13.037, 1.4, 26.98, 2.514, 1.100911),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -8.41e-05, 1.16e-06, -5.72e-08, 8.15e-10),
    14: (0.0, -3.6e-04, -1.68e-05, 1.4e-06, -9.77e-08),
    17: (0.0, 9.09e-06, 2.92e-06, -1.42e-07, 2.86e-09),
}  # fmt: skip


def rows(d2, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (25.448, 3.835, (1.72916, 54.7)),  # 1
        (261.863, d2, None),
        (52.775, 1.0, (1.834, 37.3)),
        (8.288, 3.508, None),
        (INF, 11.0, (1.58913, 61.3)),  # 5
        (INF, 0.323, None),
        (-69.338, 0.8, (1.8047, 41)),
        (14.737, 0.792, None),
        (19.229, 2.3, (1.84666, 23.8)),
        (-49.225, d10, None),  # 10: stop
        (INF, 0.9, None),
        (7.552, 1.8, (1.72916, 54.7)),
        (47.305, 1.619, None),
        (8.803, 1.9, (1.66547, 55.2)),
        (-87.326, 0.7, (1.84666, 23.8)),  # 15
        (5.147, d16, None),
        (8.381, 0.876, (1.66547, 55.2)),
        (8.456, 1.99, (1.7552, 27.5)),
        (28.138, d19, None),
        (INF, 2.1, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426084B2/embodiment-6")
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
