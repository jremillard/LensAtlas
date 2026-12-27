"""US7423810B2/embodiment-8: zoom lens, 9 elements, 5.73 to 22.85 mm. Optiland 0.7.1.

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
    1: (5.73, 4.0, 0.8, 18.35, 6.45, 4.11, 1.125553),
    2: (13.77, 4.0, 9.5, 8.59, 18.3, 1.85, 1.073297),
    3: (22.85, 4.0, 11.41, 1.4, 26.85, 0.76, 1.124506),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -9.36e-05, -1.96e-06, 1.33e-07, -3.03e-09),
    14: (0.0, -3.02e-04, -6.1e-06, -1e-06, 8.61e-08),
    17: (0.0, 1.65e-05, 6.68e-06, -3.31e-07, 6e-09),
}  # fmt: skip


def rows(d2, d10, d16, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (32.538, 3.21, (1.72916, 54.7)),  # 1
        (848.474, d2, None),
        (37.834, 1.0, (1.834, 37.3)),
        (7.186, 4.69, None),
        (INF, 11.0, (1.58913, 61.3)),  # 5
        (INF, 1.05, None),
        (-21.967, 0.8, (1.8047, 41)),
        (31.348, 0.79, None),
        (93.744, 2.3, (1.84666, 23.8)),
        (-17.205, d10, None),  # 10: stop
        (INF, 0.9, None),
        (8.133, 1.8, (1.72916, 54.7)),
        (73.844, 1.62, None),
        (8.667, 1.9, (1.66547, 55.2)),
        (-106.838, 0.7, (1.84666, 23.8)),  # 15
        (5.355, d16, None),
        (12.628, 1.3, (1.66547, 55.2)),
        (20.026, 1.58, (1.7552, 27.5)),
        (-78.343, d19, None),
        (INF, 2.1, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7423810B2/embodiment-8")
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
