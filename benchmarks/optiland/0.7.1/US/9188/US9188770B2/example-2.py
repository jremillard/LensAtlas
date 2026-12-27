"""US9188770B2/example-2: zoom lens, 12 elements, 6.07 to 63.12 mm, f/2.83 to 2.84. Optiland 0.7.1.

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
    1: (6.07, 2.83, 1.0, 22.02, 1.24, 3.54, 6.66),
    2: (19.63, 2.84, 13.85, 7.85, 6.79, 4.79, 3.9),
    3: (63.12, 2.84, 26.11, 1.62, 7.84, 8.4, 1.66),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, -1.1392e-05, -2.03573e-07, 0.0),
    13: (0.0, -8.31293e-05, 5.94132e-07, 0.0),
    14: (0.0, 1.87727e-04, 2.01285e-07, 0.0),
    21: (0.0, 1.93076e-05, 0.0, 0.0),
    23: (0.0, 3.46753e-05, -1.5735e-06, 5.6045e-09),
}  # fmt: skip


def rows(d5, d11, d19, d21, d23):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (42.307, 1.0, (1.84666, 23.78)),  # 1
        (30.737, 4.28, (1.497, 81.54)),
        (-401.369, 0.18, None),
        (26.342, 2.83, (1.497, 81.54)),
        (65.92, d5, None),  # 5
        (116.602, 0.4, (1.883, 40.76)),
        (8.895, 3.15, None),
        (-12.156, 0.4, (1.7725, 49.6)),
        (36.438, 0.25, None),
        (24.562, 1.21, (2.103, 18.05)),  # 10
        (-110.435, d11, None),
        (INF, 0.66, None),  # 12: stop
        (11.124, 3.08, (1.72903, 54.04)),
        (-32.464, 0.12, None),
        (18.451, 1.81, (1.51633, 64.14)),  # 15
        (45.329, 0.71, (1.84666, 23.78)),
        (9.344, 1.14, None),
        (21.264, 3.34, (1.497, 81.54)),
        (-11.666, d19, None),
        (-226.2, 0.4, (1.53071, 55.6)),  # 20
        (8.496, d21, None),
        (21.305, 2.4, (1.53071, 55.6)),
        (-19.973, d23, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 25
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9188770B2/example-2")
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
