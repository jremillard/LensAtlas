"""US8928993B2/example-5: zoom lens, 9 elements, 5.04 to 24.45 mm, f/2.04 to 3.11. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d2, d8, d16, d18
    1: (5.04, 2.04, 0.3, 22.73, 4.18, 2.8),
    2: (10.88, 2.47, 5.8, 7.74, 4.99, 6.12),
    3: (24.45, 3.11, 16.48, 1.45, 10.33, 7.83),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, 8.99939e-05, -7.31309e-07, 0.0),
    6: (0.0, 8.66142e-05, -1.3766e-06, 0.0),
    10: (0.0, -1.61669e-04, -1.88985e-06, -3.85013e-08),
    11: (0.0, 2.30075e-05, -3.97947e-07, 0.0),
    16: (0.0, 2.17691e-04, 7.02441e-06, -3.73778e-07),
    17: (0.0, -1.14736e-04, 4.29259e-07, 0.0),
}  # fmt: skip


def rows(d2, d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (23.558, 2.52, (1.437, 95.1)),  # 1
        (-350.0, d2, None),
        (227.639, 0.5, (1.883, 40.76)),
        (7.929, 3.69, None),
        (-28.111, 0.5, (1.883, 40.76)),  # 5
        (42.109, 0.2, None),
        (18.962, 1.7, (1.92286, 20.88)),
        (-110.652, d8, None),
        (INF, 0.1, None),  # 9: stop
        (7.986, 2.0, (1.7432, 49.34)),  # 10
        (-688.203, 0.1, None),
        (8.665, 2.1, (1.883, 40.76)),
        (103.576, 0.4, (1.84666, 23.78)),
        (4.659, 2.2, None),
        (7.0, 1.1, (1.497, 81.61)),  # 15
        (8.673, d16, None),
        (10.874, 1.8, (1.52542, 55.78)),
        (138.834, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8928993B2/example-5")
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
