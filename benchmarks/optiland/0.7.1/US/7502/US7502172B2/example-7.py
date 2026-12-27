"""US7502172B2/example-7: zoom lens, 7 elements, 6.5 to 18.6 mm, f/3.3 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.5, 3.3, 13.21, 2.66, 2.38),
    2: (10.7, 4.3, 7.02, 6.58, 1.85),
    3: (18.6, 6.0, 1.98, 12.06, 2.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.7516, 1.2358e-05, 1.6437e-05, -2.308e-07, -6.527e-10),
    2: (4.2647, -2.3091e-04, 9.5848e-06, 7.535e-07, -2.5412e-08),
    3: (-1.8544, 7.5794e-04, -3.3738e-05, 0.0, 0.0),
    11: (-0.9391, -8.6045e-05, 1.9294e-06, -1.2024e-06, 4.1048e-08),
    12: (0.0, -1.9309e-03, 3.2847e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-14.12, 0.9, (1.497, 81.54)),  # 1
        (21.36, d2, None),
        (5.06, 1.34, (1.8061, 40.92)),
        (-28.73, 0.1, None),
        (INF, 0.21, None),  # 5: stop
        (9.71, 1.33, (1.8044, 39.59)),
        (-9.9, 0.01, (1.56384, 60.67)),
        (-9.9, 0.6, (1.80518, 25.42)),
        (3.06, d9, None),
        (-61.52, 2.35, (1.52542, 55.78)),  # 10
        (-6.61, d11, None),
        (-11.51, 1.0, (1.52542, 55.78)),
        (-8.59, 0.13, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.2, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-7")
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
