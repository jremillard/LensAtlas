"""US8804249B2/example-2: zoom lens, 10 elements, 5.04 to 24.2 mm, f/1.85 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (5.04, 1.85, 0.3, 19.72, 3.5, 4.7),
    2: (10.7, 2.24, 5.57, 8.15, 4.44, 7.68),
    3: (24.2, 2.85, 12.98, 1.8, 8.05, 10.34),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.27878e-04, -2.89838e-06, 1.98668e-08),
    12: (0.0, 2.565e-04, -5.47367e-06, 1.01305e-07),
    17: (0.0, -6.63319e-05, 6.86659e-06, 7.38835e-07),
    18: (0.0, -7.92162e-05, 9.75416e-07, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (24.131, 0.65, (1.94595, 17.98)),  # 1
        (18.303, 2.45, (1.83481, 42.71)),
        (103.98, d3, None),
        (48.744, 0.4, (1.91082, 35.25)),
        (6.739, 3.85, None),  # 5
        (-19.902, 0.4, (1.91082, 35.25)),
        (33.143, 0.1, None),
        (17.537, 1.8, (1.94595, 17.98)),
        (-64.614, d9, None),
        (INF, 0.1, None),  # 10: stop
        (7.7, 2.37, (1.7432, 49.34)),
        (-56.358, 0.1, None),
        (13.167, 2.09, (1.71999, 50.23)),
        (-19.231, 0.4, (1.76182, 26.52)),
        (5.673, 1.55, None),  # 15
        (-83.333, 0.85, (1.497, 81.54)),
        (-17.125, d17, None),
        (11.423, 1.5, (1.52542, 55.78)),
        (47.619, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-2")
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
