"""US8446512B2/example-5: zoom lens, 7 elements, 15 to 43.2 mm, f/3.88 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (15.0, 3.88, 26.33, 2.38, 6.14),
    2: (31.5, 5.6, 6.78, 10.52, 12.57),
    3: (43.2, 6.83, 2.0, 15.55, 17.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.447, -8.16356e-06, -1.43419e-08, -3.50802e-10, 0.0),
    10: (0.0, 3.33768e-04, 3.18128e-06, 5.43295e-08, 2.44257e-09),
    12: (0.0, 4.04315e-05, -2.89519e-07, 2.58942e-09, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (1364.48, 1.0, (1.7432, 49.34)),  # 1
        (12.109, 4.34, None),
        (19.946, 2.79, (1.8081, 22.76)),
        (40.0, d4, None),
        (INF, 1.18, None),  # 5: stop
        (9.255, 2.9, (1.8061, 40.92)),
        (84.927, 1.37, (1.7552, 27.51)),
        (6.912, 0.37, None),
        (7.518, 4.39, (1.52542, 55.78)),
        (43.935, d10, None),  # 10
        (271.958, 1.0, (1.52542, 55.78)),
        (27.27, d12, None),
        (144.46, 4.5, (1.51633, 64.14)),
        (-27.024, 12.64, None),
        (INF, 2.66, (1.51633, 64.14)),  # 15
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8446512B2/example-5")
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
