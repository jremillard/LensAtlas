"""US7403341B2/data-11: zoom lens, 4 elements, 5.909 to 17.11 mm, f/3.35 to 5.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.909, 3.35, 12.46, 8.4),
    2: (11.818, 4.57, 4.1, 13.1),
    3: (17.11, 5.67, 1.51, 17.38),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.835, 6.72372e-04, -8.32895e-06, 1.03527e-07, 0.0),
    6: (-0.825, 1.18328e-03, 1.04436e-04, -8.4112e-06, 8.39173e-07),
    8: (0.0, 2.25904e-03, 2.54243e-04, -2.28439e-05, 4.60983e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (67.974, 1.0, (1.7432, 49.34)),  # 1
        (4.359, 1.59, None),
        (6.938, 1.83, (2.0033, 28.27)),
        (11.039, d4, None),
        (INF, -0.5, None),  # 5
        (4.141, 3.59, (1.497, 81.61)),
        (-7.008, 1.53, (1.68893, 31.08)),
        (-35.323, d8, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 10
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.6, None),  # 12: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7403341B2/data-11")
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
