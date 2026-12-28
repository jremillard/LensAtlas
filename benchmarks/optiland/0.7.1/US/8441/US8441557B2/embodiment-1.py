"""US8441557B2/embodiment-1: zoom lens, 13 elements, 2.341 to 63.214 mm, f/1.89 to 3.48. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d7, d12, d15, d19
    1: (2.341, 1.89, 0.798, 21.679, 6.918, 2.233),
    2: (12.186, 2.49, 14.772, 7.705, 3.945, 5.207),
    3: (63.214, 3.48, 21.577, 0.9, 6.864, 2.288),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, -2.12e-04, 1.3e-05, 1.49e-06, -5.03e-08),
    9: (0.0, -5.14e-04, 1.88e-05, -1.64e-06, 6.86e-07),
    14: (0.0, -2.73e-04, -1.68e-06, 4.7e-07, 0.0),
    15: (0.0, -2.46e-04, 2.12e-06, 4.23e-07, 0.0),
    16: (0.0, -2.74e-04, 1.07e-06, 2.22e-08, 0.0),
    20: (0.0, -1.57e-03, 3.77e-04, -4.15e-05, 1.43e-06),
    21: (0.0, -1.91e-03, 3.04e-04, -2e-05, -6.65e-07),
    22: (0.0, 8.88e-04, -2.45e-04, 5.16e-05, -3.41e-06),
    23: (0.0, 3.62e-03, -4.79e-04, 1.05e-04, -8e-06),
}  # fmt: skip


def rows(d7, d12, d15, d19):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (-73.721, 1.5, (1.847, 23.78)),  # 1
        (54.25, 4.2, (1.593, 68.62)),
        (-46.112, 0.15, None),
        (60.955, 2.026, (1.697, 55.46)),
        (-165.279, 0.15, None),  # 5
        (22.622, 1.889, (1.883, 40.81)),
        (47.743, d7, None),
        (240.423, 0.6, (1.851, 40.1)),
        (5.713, 1.751, None),
        (-6.612, 0.4, (1.883, 40.81)),  # 10
        (9.38, 1.4, (1.946, 17.98)),
        (-23.5, d12, None),
        (INF, 1.0, None),  # 13: stop
        (19.409, 2.3, (1.583, 59.46)),
        (-28.154, d15, None),  # 15
        (11.806, 1.9, (1.821, 42.71)),
        (INF, 1.0, (1.923, 20.88)),
        (9.845, 1.812, (1.639, 55.45)),
        (-12.477, d19, None),
        (172.006, 0.6, (1.623, 58.2)),  # 20
        (5.454, 2.87, None),
        (6.543, 2.7, (1.497, 81.56)),
        (-12.975, 1.498, None),
        (INF, 0.3, (1.517, 64.2)),
        (INF, 0.25, None),  # 25
        (INF, 0.5, (1.517, 64.2)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8441557B2/embodiment-1")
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
