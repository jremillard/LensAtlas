"""US7471453B2/embodiment-5: zoom lens, 9 elements, 5.83 to 28.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22; F/4 is assumed, no result depends on it
    1: (5.83, 4.0, 0.8, 28.037, 3.211, 4.2, 1.092412),
    2: (11.59, 4.0, 9.981, 15.627, 6.211, 4.422, 1.054979),
    3: (28.99, 4.0, 17.251, 0.687, 13.852, 4.458, 1.09743),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.55e-04, 9.37e-06, -1.24e-07, 5.37e-10),
    10: (0.0, -2.12e-04, 9.18e-06, -8.61e-08, -9.73e-12),
    16: (0.0, -3.65e-04, -1.1e-05, -1.72e-07, 4.51e-09),
    19: (0.0, -5.61e-05, 2.15e-06, -7.85e-08, 1.23e-09),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (31.342, 1.0, (1.84666, 23.8)),  # 1
        (24.108, 9.041, None),
        (INF, 21.999, (1.84666, 23.8)),
        (INF, 0.3, None),
        (26.664, 3.694, (1.72916, 54.7)),  # 5
        (-3977.414, d6, None),
        (20.695, 1.0, (1.8061, 33.3)),
        (8.587, 4.296, None),
        (-32.379, 0.8, (1.66547, 55.2)),
        (15.056, 0.792, None),  # 10
        (14.436, 2.3, (1.84666, 23.8)),
        (80.361, d12, None),  # 12: stop
        (INF, 0.9, None),
        (7.837, 1.8, (1.72916, 54.7)),
        (78.733, 1.619, None),  # 15
        (9.314, 1.9, (1.66547, 55.2)),
        (3273.257, 0.7, (1.84666, 23.8)),
        (5.67, d18, None),
        (8.483, 2.15, (1.8047, 41)),
        (18.884, d20, None),  # 20
        (INF, 2.1, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7471453B2/embodiment-5")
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
