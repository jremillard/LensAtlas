"""US12769100B2/table-10: zoom lens, 19 elements, 41.248 to 485.008 mm, f/4.61 to 8.2. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d22, d27, d29, d32, d34
    1: (41.248, 4.605, 1.0, 29.346, 10.948, 12.626, 7.978, 7.248, 13.492),
    2: (141.384, 6.501, 49.824, 13.49, 2.48, 14.231, 6.373, 6.348, 26.39),
    3: (485.008, 8.2, 73.207, 1.5, 10.51, 1.128, 19.476, 3.038, 53.786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    23: (0.0, -3.52424e-06, -3.64066e-08, 2.39624e-09, -4.05257e-11, 2.85205e-13),
    24: (0.0, 1.26778e-05, -1.01983e-08, 1.40512e-09, -2.9057e-11, 2.37507e-13),
}  # fmt: skip


def rows(d5, d13, d22, d27, d29, d32, d34):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (123.084, 1.2, (1.8707, 40.73)),  # 1
        (62.86, 8.867, (1.437, 95.1)),
        (-1888.659, 0.2, None),
        (62.147, 8.65, (1.497, 81.61)),
        (2547.487, d5, None),  # 5
        (27.364, 0.8, (1.83481, 42.72)),
        (16.044, 4.65, None),
        (-48.004, 0.8, (1.72916, 54.67)),
        (94.714, 0.202, None),
        (25.688, 3.423, (1.85451, 25.15)),  # 10
        (-380.211, 5.641, None),
        (-30.83, 1.0, (1.8042, 46.5)),
        (147.357, d13, None),
        (INF, 1.5, None),  # 14: stop
        (66.258, 2.168, (1.8061, 40.73)),  # 15
        (-357.546, 0.201, None),
        (83.859, 3.529, (1.69895, 30.05)),
        (-26.655, 0.8, (2.001, 29.13)),
        (290.007, 0.506, None),
        (39.524, 1.0, (1.8707, 40.73)),  # 20
        (23.677, 4.0, (1.497, 81.61)),
        (-84.948, d22, None),
        (39.371, 3.298, (1.59201, 67.02)),
        (-33.102, 0.7, None),
        (-72.9, 0.8, (2.001, 29.13)),  # 25
        (40.966, 2.746, (1.62004, 36.3)),
        (-54.85, d27, None),
        (60.904, 0.8, (1.59282, 68.62)),
        (22.079, d29, None),
        (-76.129, 0.8, (1.72916, 54.67)),  # 30
        (19.496, 4.783, (1.6727, 32.17)),
        (-28.648, d32, None),
        (-28.495, 0.8, (1.8707, 40.73)),
        (-4654.016, d34, None),
        (INF, 2.5, (1.5168, 64.2)),  # 35
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12769100B2/table-10")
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
