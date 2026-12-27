"""US7656589B2/table-40: zoom lens, 12 elements, 4.25 to 40.84 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d10, d16, d19, d23; F/4 is assumed, no result depends on it
    1: (4.25, 4.0, 0.7, 12.82, 2.666, 3.42, 0.885406),
    2: (20.44, 4.0, 13.781, 2.577, 7.789, 8.581, 0.895444),
    3: (40.84, 4.0, 20.206, 0.9, 11.297, 4.703, 0.909209),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -4.52e-04, 1.47e-05, -1.05e-06, -8.69e-08),
    10: (0.0, -2.24e-04, -1.12e-05, 8.16e-07, -4.57e-08),
    14: (0.0, -1.59e-03, -6.27e-05, -3.92e-06, -5.29e-07),
    20: (0.0, 4.11e-04, 1.52e-05, 3.87e-06, 0.0),
    21: (0.0, 1.3e-03, -5.15e-05, 8.53e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (44.413, 0.85, (1.84666, 23.8)),  # 1
        (26.433, 3.141, (1.497, 81.6)),
        (-128.561, 0.15, None),
        (20.186, 2.17, (1.72916, 54.7)),
        (42.317, d5, None),  # 5
        (114.594, 1.0, (1.8047, 41)),
        (4.187, 2.971, None),
        (-11.251, 0.72, (1.48749, 70.4)),
        (20.348, 1.587, (1.9982, 20.6)),
        (-45.169, d10, None),  # 10: stop
        (INF, 0.9, None),
        (4.607, 2.012, (1.497, 81.6)),
        (-80.0, 0.999, None),
        (9.54, 1.387, (1.80359, 40.8)),
        (24.907, 0.58, (1.84666, 23.8)),  # 15
        (5.477, d16, None),
        (11.648, 2.2, (1.48749, 70.4)),
        (-21.54, 0.6, (1.84666, 23.8)),
        (-40.812, d19, None),
        (18.749, 1.196, (1.5168, 64.2)),  # 20
        (-67.041, 0.661, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-40")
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
