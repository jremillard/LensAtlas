"""US7471453B2/embodiment-3: zoom lens, 8 elements, 5.81 to 23.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d6, d10, d16, d18, d20; F/4 is assumed, no result depends on it
    1: (5.81, 4.0, 0.7, 20.0, 7.142, 0.998, 1.104693),
    2: (11.61, 4.0, 10.04, 9.212, 7.29, 2.299, 1.066799),
    3: (23.19, 4.0, 15.843, 0.3, 10.899, 1.79, 1.115361),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.35e-04, -1.65e-06, -2.82e-08, 3.95e-10),
    8: (0.0, 9.38e-05, -1.74e-06, 9.24e-09, -4e-09),
    14: (0.0, -7.14e-04, 8.27e-07, -6.21e-06, 4.36e-07),
    17: (0.0, -3.47e-05, 1.77e-06, 2.34e-08, 2.22e-10),
}  # fmt: skip


def rows(d6, d10, d16, d18, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (26.433, 1.0, (1.84666, 23.8)),  # 1
        (13.068, 4.195, None),
        (INF, 12.0, (1.84666, 23.8)),
        (INF, 0.3, None),
        (30.525, 3.323, (1.72916, 54.7)),  # 5
        (-28.97, d6, None),
        (-17.932, 0.8, (1.66547, 55.2)),
        (7.149, 0.792, None),
        (8.668, 2.3, (1.84666, 23.8)),
        (17.616, d10, None),  # 10: stop
        (INF, 1.9, None),
        (7.079, 1.8, (1.72916, 54.7)),
        (770.451, 1.619, None),
        (9.327, 1.9, (1.66547, 55.2)),
        (-28.836, 0.7, (1.84666, 23.8)),  # 15
        (5.49, d16, None),
        (8.399, 2.15, (1.8047, 41)),
        (18.335, d18, None),
        (INF, 2.1, (1.5168, 64.2)),
        (INF, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7471453B2/embodiment-3")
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
