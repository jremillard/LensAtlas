"""USRE39899E/example-2: zoom lens, 9 elements, 2.924 to 8.425 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d10, d16, d18; F/4 is assumed, no result depends on it
    1: (2.924, 4.0, 0.36, 4.46, 2.85, 1.02, 2.688644),
    2: (5.049, 4.0, 2.53, 2.29, 1.7, 1.85, 3.003357),
    3: (8.425, 4.0, 4.14, 0.69, 0.5, 1.88, 4.179174),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (-0.218, -4.7909e-03, 7.18792e-04, -2.84416e-04, 4.21243e-05),
}  # fmt: skip


def rows(d3, d9, d10, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (9.603, 0.64, (1.84666, 23.78)),  # 1
        (6.804, 2.74, (1.60311, 60.64)),
        (121.247, d3, None),
        (21.867, 0.41, (1.6516, 58.55)),
        (2.74, 1.87, None),  # 5
        (-17.627, 0.37, (1.56384, 60.67)),
        (10.992, -0.01, None),
        (4.352, 0.93, (1.80518, 25.42)),
        (6.985, d9, None),
        (INF, d10, None),  # 10: stop
        (6.533, 1.96, (1.6779, 55.34)),
        (-6.275, 0.45, None),
        (6.079, 1.25, (1.60311, 60.64)),
        (-9.868, 0.07, None),
        (25.676, 0.37, (1.84666, 23.78)),  # 15
        (2.938, d16, None),
        (7.544, 0.91, (1.58913, 61.14)),
        (-46.01, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE39899E/example-2")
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
