"""US7333274B2/example-2: zoom lens, 8 elements, 6.036 to 17.569 mm, f/1.84 to 2.25. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (6.036, 1.84, 1.0, 14.72, 4.0, 2.4),
    2: (10.036, 2.01, 7.78, 6.6, 4.41, 3.95),
    3: (17.569, 2.25, 16.27, 1.48, 6.92, 5.15),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.745, -7.12068e-05, -2.50846e-07, -9.36369e-08, 0.0),
    11: (-6.961, -4.69818e-05, -9.69203e-07, -7.71201e-08, 0.0),
    15: (2.346, -1.80684e-04, -4.97044e-06, 1.8491e-07, -4.67999e-09),
    16: (-50.0, 5.6725e-05, 7.71481e-07, 1.45774e-08, 0.0),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (24.743, 4.8, (1.497, 81.54)),  # 1
        (237.149, d2, None),
        (29.187, 1.4, (2.0033, 28.27)),
        (7.467, 3.91, None),
        (-32.614, 1.3, (1.7725, 49.6)),  # 5
        (16.61, 0.34, None),
        (14.576, 2.6, (1.92286, 20.88)),
        (-202.956, d8, None),
        (INF, 1.0, None),  # 9: stop
        (11.593, 3.0, (1.8061, 40.73)),  # 10
        (-35.595, 0.3, None),
        (9.122, 3.3, (1.7725, 49.6)),
        (-19.178, 0.86, (1.92286, 20.88)),
        (5.461, d14, None),
        (12.339, 3.0, (1.81474, 37.03)),  # 15
        (-78.327, d16, None),
        (INF, 0.95, (1.54771, 62.84)),
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.0, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7333274B2/example-2")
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
