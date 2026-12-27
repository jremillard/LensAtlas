"""US8643764B2/table-11: zoom lens, 10 elements, 6.05 to 23.46 mm, f/1.83 to 3.51. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d17, d19
    1: (6.05, 1.83, 30.94, 4.14, 4.12),
    2: (11.88, 2.34, 10.33, 9.9, 5.84),
    3: (23.46, 3.51, 1.86, 28.22, 3.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.739, 5.40475e-05, -4.01176e-08, -2.19141e-09, -1.10922e-11),
    8: (-0.988, 8.30299e-06, 8.04417e-07, 0.0, 0.0),
    9: (0.0, 2.97081e-05, 8.68368e-07, 0.0, 0.0),
    15: (0.0, 2.34582e-05, -6.75547e-07, 0.0, 0.0),
    20: (0.0, -1.60966e-04, 2.52705e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d17, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (24.314, 1.3, (1.58313, 59.38)),  # 1
        (12.15, 4.68, None),
        (-64.321, 1.2, (1.816, 46.62)),
        (13.543, 3.2, None),
        (22.75, 2.51, (2.00069, 25.46)),  # 5
        (111.688, d6, None),
        (INF, 0.34, None),  # 7: stop
        (16.371, 2.09, (1.7432, 49.34)),
        (-298.832, 0.1, None),
        (7.995, 2.66, (1.734, 51.47)),  # 10
        (15.184, 0.8, (1.76182, 26.52)),
        (5.954, 2.05, None),
        (-100.0, 0.7, (1.69895, 30.13)),
        (15.876, 2.48, (1.51633, 64.14)),
        (-15.347, 0.5, None),  # 15
        (INF, 0.1, (1.585, 30)),
        (INF, d17, None),
        (18.758, 2.02, (1.48749, 70.23)),
        (-478.198, d19, None),
        (38.098, 1.5, (1.58313, 59.38)),  # 20
        (484.097, 2.68, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8643764B2/table-11")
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
