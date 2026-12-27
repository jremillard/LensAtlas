"""US8976459B2/example-6: zoom lens, 12 elements, 5.06 to 24.29 mm, f/1.53 to 2.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d18, d20, d22
    1: (5.06, 1.53, 0.3, 19.28, 1.2, 2.0, 3.29),
    2: (11.08, 1.87, 6.5, 7.62, 2.29, 2.61, 5.01),
    3: (24.29, 2.44, 14.01, 1.86, 5.5, 4.52, 3.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, -1.4341e-04, 1.79378e-06, -1.4806e-08, 0.0),
    12: (0.0, 1.27989e-04, 2.96546e-06, -2.98199e-08, 0.0),
    18: (0.0, -1.63967e-04, -9.00192e-07, 1.68214e-08, 0.0),
    20: (0.0, 1.56603e-04, 2.92596e-06, -8.64059e-07, 0.0),
    21: (0.0, 2.55327e-05, 5.81309e-07, -2.569e-08, -7.7028e-10),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (25.56, 0.6, (1.94595, 17.98)),  # 1
        (20.0, 3.03, (1.72916, 54.68)),
        (368.464, d3, None),
        (137.85, 0.4, (1.883, 40.76)),
        (7.513, 4.0, None),  # 5
        (-20.769, 0.4, (1.883, 40.76)),
        (59.452, 0.1, None),
        (20.577, 1.46, (1.94595, 17.98)),
        (-128.295, d9, None),
        (INF, 0.1, None),  # 10: stop
        (8.479, 2.16, (1.85135, 40.1)),
        (651.837, 0.1, None),
        (9.89, 1.71, (2.001, 29.13)),
        (26.407, 0.4, (1.92286, 20.88)),
        (5.352, 1.13, None),  # 15
        (15.498, 0.4, (1.78472, 25.68)),
        (6.743, 2.8, (1.59201, 67.02)),
        (-15.973, d18, None),
        (320.997, 0.4, (1.497, 81.54)),
        (8.351, d20, None),  # 20
        (9.152, 1.7, (1.58313, 59.38)),
        (100.0, d22, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8976459B2/example-6")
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
