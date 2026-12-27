"""US7589910B2/embodiment-2: zoom lens, 11 elements, 5.2 to 14.99 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d7, d17, d19, d21; F/4 is assumed, no result depends on it
    1: (5.2, 4.0, 21.394, 3.67, 3.942, 0.600188),
    2: (8.83, 4.0, 7.964, 7.459, 4.803, 0.600464),
    3: (14.99, 4.0, 1.817, 17.706, 2.819, 0.599577),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-1.0, 1.04029e-04, -2.77447e-07, -6.56948e-08, 1.04196e-09),
    17: (-1.0, 1.48398e-04, 1.72916e-05, -3.99171e-06, 1.80296e-07),
    19: (-1.0, 7.02797e-05, -7.99511e-06, 1.94122e-07, -2.22699e-09),
}  # fmt: skip


def rows(d7, d17, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (23.933, 1.6, (1.7331, 48.89)),  # 1
        (9.257, 4.18, None),
        (-120.099, 1.2, (1.7725, 49.6)),
        (11.127, 3.62, None),
        (19.306, 3.69, (1.801, 34.97)),  # 5
        (-32.934, 1.0, (1.757, 47.82)),
        (336.795, d7, None),
        (INF, 1.0, None),  # 8: stop
        (7.961, 1.68, (1.7725, 49.6)),
        (27.338, 0.65, None),  # 10
        (8.555, 1.36, (1.7432, 49.34)),
        (15.735, 0.7, (1.801, 34.97)),
        (4.0, 2.19, (1.48749, 70.24)),
        (6.098, 0.35, None),
        (10.495, 0.61, (1.69895, 30.13)),  # 15
        (6.28, 1.84, (1.43875, 94.94)),
        (-75.82, d17, None),
        (12.809, 2.5, (1.43875, 94.94)),
        (-282.974, d19, None),
        (INF, 1.24, (1.5168, 64.2)),  # 20
        (INF, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7589910B2/embodiment-2")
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
