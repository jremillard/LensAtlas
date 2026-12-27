"""US8218247B2/embodiment-4: zoom lens, 6 elements, 4.08 to 17.5 mm, f/2.83 to 5.95. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.08, 2.83, 15.2, 3.038, 2.255),
    2: (8.46, 4.07, 4.734, 7.144, 2.563),
    3: (17.5, 5.95, 0.3, 16.91, 1.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.7397e-04, 4.4618e-06, -3.7692e-08, 1.489e-10),
    2: (-0.86542, 9.196e-05, -8.6551e-07, -7.3756e-08, 7.9203e-09),
    3: (-0.15887, 1.4068e-04, -5.8178e-06, 9.1772e-08, 1.4014e-09),
    5: (0.97096, -1.8229e-03, 1.4076e-04, -3.7792e-05, 5.3775e-06),
    6: (-695.99, 5.3952e-03, 2.272e-04, -1.6646e-06, 1.5814e-05),
    11: (0.0, 7.6005e-04, -6.1201e-05, 8.3076e-07, 5.6145e-26),
    12: (0.0, 1.73e-03, -1.0262e-04, 1.9453e-06, -1.0767e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (26.948, 1.015, (1.85135, 40.1)),  # 1
        (5.025, 2.078, None),
        (9.0285, 1.467, (2.00178, 19.3)),
        (14.4948, d4, None),
        (4.011, 1.27, (1.58313, 59.46)),  # 5
        (36.995, 0.15, None),
        (7.837, 0.98, (1.883, 40.81)),
        (-4.8, 0.4, (1.68893, 31.16)),
        (3.171, 0.6, None),
        (INF, d10, None),  # 10: stop
        (29.633, 1.479, (1.55332, 71.68)),
        (-12.459, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.56883, 56.04)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8218247B2/embodiment-4")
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
