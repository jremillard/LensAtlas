"""US9188770B2/example-1: zoom lens, 12 elements, 6.1 to 62.92 mm, f/2.8 to 2.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d19, d21, d23
    1: (6.1, 2.8, 0.99, 27.98, 1.29, 2.63, 6.41),
    2: (18.56, 2.8, 15.88, 11.23, 5.68, 4.96, 4.02),
    3: (62.92, 2.85, 31.89, 2.28, 4.81, 9.34, 2.69),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, 3.46605e-05, -4.20407e-07, 0.0),
    9: (0.0, -3.63877e-06, -5.38516e-07, 0.0),
    13: (0.0, -9.77271e-05, -3.43776e-07, -3.7713e-09),
    14: (0.0, 7.41385e-05, -4.92054e-07, 6.9674e-09),
    19: (0.0, 2.32344e-06, 0.0, 0.0),
    20: (0.0, -1.29535e-05, 0.0, 0.0),
    21: (0.0, 5.60767e-05, 0.0, 0.0),
    22: (0.0, -1.597e-04, 1.4999e-06, 0.0),
    23: (0.0, -5.51926e-05, 1.57462e-06, -1.18405e-08),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (46.38, 1.1, (1.84666, 23.78)),  # 1
        (34.46, 4.5, (1.497, 81.54)),
        (-733.704, 0.18, None),
        (30.693, 2.68, (1.497, 81.54)),
        (73.339, d5, None),  # 5
        (-232.961, 0.4, (1.883, 40.76)),
        (9.734, 4.14, None),
        (-18.836, 0.5, (1.74156, 49.21)),
        (137.632, 0.1, None),
        (34.325, 1.71, (1.94595, 17.98)),  # 10
        (-69.795, d11, None),
        (INF, 0.0, None),  # 12: stop
        (9.782, 3.0, (1.74156, 49.21)),
        (-123.245, 0.1, None),
        (12.882, 2.24, (1.59282, 68.63)),  # 15
        (36.663, 0.5, (1.84666, 23.78)),
        (7.155, 1.75, None),
        (18.641, 1.96, (1.58233, 59.3)),
        (-23.188, d19, None),
        (118.843, 0.5, (1.53071, 55.69)),  # 20
        (11.107, d21, None),
        (80.0, 1.69, (1.53071, 55.69)),
        (-16.169, d23, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.59, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9188770B2/example-1")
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
