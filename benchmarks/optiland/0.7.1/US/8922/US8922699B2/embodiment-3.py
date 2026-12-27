"""US8922699B2/embodiment-3: zoom lens, 17 elements, 25.8 to 94.05 mm, f/3.55 to 3.54. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d13, d22, d26
    1: (25.8, 3.55, 1.2, 20.722, 0.992, 7.039),
    2: (49.26, 3.55, 11.42, 10.502, 2.966, 5.065),
    3: (94.05, 3.54, 19.422, 2.5, 1.295, 6.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.8468, 4.13354e-05, 1.44507e-07, -1.21059e-10, 4.59113e-12),
    16: (0.0, 4.76472e-05, 1.71459e-07, 0.0, 0.0),
    17: (0.0, -1.51881e-05, 4.62539e-08, -5.1064e-10, 1.31745e-12),
    26: (0.0, -1.73573e-06, -1.92263e-07, -6.02862e-10, 9.86063e-12),
}  # fmt: skip


def rows(d5, d13, d22, d26):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (98.151, 1.4, (1.84666, 23.8)),  # 1
        (45.3791, 7.062, (1.59282, 68.6)),
        (-206.2532, 0.3, None),
        (32.7607, 5.44, (1.72916, 54.7)),
        (113.5786, d5, None),  # 5
        (167.8802, 1.1, (2.001, 29.1)),
        (14.5482, 3.49, None),
        (-36.5927, 0.8, (1.91082, 35.3)),
        (75.0805, 0.5, None),
        (32.2931, 2.54, (1.94595, 18)),  # 10
        (-42.1327, 0.565, None),
        (-23.9549, 0.8, (1.7725, 49.6)),
        (-154.0309, d13, None),
        (INF, 1.2, None),  # 14: stop
        (17.0341, 3.065, (1.59201, 67)),  # 15
        (306.9653, 2.5, None),
        (49.9891, 3.884, (1.61881, 63.9)),
        (-22.3637, 0.8, (1.69895, 30.1)),
        (-47.7575, 0.5, None),
        (26.2682, 0.8, (1.91082, 35.3)),  # 20
        (10.8384, 5.107, (1.5168, 64.2)),
        (-27.0894, d22, None),
        (66.4235, 1.708, (1.84666, 23.8)),
        (-104.4315, 0.7, (1.72916, 54.7)),
        (13.9764, 0.25, (1.5361, 41.2)),  # 25
        (14.2233, d26, None),
        (-22.8967, 3.876, (1.48749, 70.5)),
        (-9.7361, 1.2, (1.91082, 35.3)),
        (-17.7267, 16.461, None),
        (INF, 2.0, (1.5168, 64.2)),  # 30
        (INF, 2.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922699B2/embodiment-3")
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
