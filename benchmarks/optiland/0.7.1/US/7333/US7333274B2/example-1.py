"""US7333274B2/example-1: zoom lens, 9 elements, 5.967 to 17.687 mm, f/1.84 to 2.27. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d2, d10, d17, d19
    1: (5.967, 1.84, 1.0, 15.23, 3.79, 4.7),
    2: (10.171, 2.04, 7.66, 6.57, 4.38, 6.86),
    3: (17.687, 2.27, 15.98, 1.5, 8.22, 8.72),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.175, -1.5177e-04, -1.22059e-06, -6.0057e-08, 0.0),
    13: (-1.273, 2.22054e-05, -1.32154e-06, -1.69221e-08, 0.0),
    18: (-1.323, 6.11593e-05, 2.76946e-06, -4.80254e-09, 1.01832e-10),
    19: (-50.0, 5.57112e-05, 3.38998e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d10, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (22.826, 4.58, (1.51633, 64.14)),  # 1
        (112.202, d2, None),
        (28.599, 1.4, (1.883, 40.76)),
        (8.027, 2.96, None),
        (45.69, 1.2, (1.834, 37.16)),  # 5
        (11.957, 1.95, None),
        (-40.545, 1.3, (1.834, 37.16)),
        (77.198, 0.8, None),
        (21.082, 2.5, (1.92286, 20.88)),
        (-202.956, d10, None),  # 10
        (INF, 1.0, None),  # 11: stop
        (13.634, 3.0, (1.7433, 49.33)),
        (-34.94, 0.3, None),
        (9.995, 3.5, (1.497, 81.54)),
        (-16.522, 0.32, None),  # 15
        (-78.441, 0.86, (1.84666, 23.78)),
        (6.416, d17, None),
        (15.271, 3.0, (1.8061, 40.92)),
        (-52.723, d19, None),
        (INF, 0.95, (1.54771, 62.84)),  # 20
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7333274B2/example-1")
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
