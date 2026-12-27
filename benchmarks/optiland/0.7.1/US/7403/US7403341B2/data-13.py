"""US7403341B2/data-13: zoom lens, 4 elements, 5.885 to 17.041 mm, f/3.3 to 5.65. Optiland 0.7.1.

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
    1: (5.885, 3.3, 12.05, 8.39),
    2: (11.521, 4.48, 4.17, 13.02),
    3: (17.041, 5.65, 1.5, 17.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-1.148, 9.34434e-04, 1.43105e-05, -9.06925e-07, 2.34642e-08),
    6: (-0.227, -1.66242e-05, 9.999e-05, -1.35791e-05, 1.00549e-06),
    8: (0.0, 2.25782e-03, 2.26033e-04, -1.07638e-05, 2.82873e-06),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (280.308, 1.16, (1.8061, 40.92)),  # 1
        (4.306, 1.27, None),
        (7.232, 2.09, (2.00069, 25.46)),
        (15.661, d4, None),
        (INF, -0.5, None),  # 5
        (4.129, 3.8, (1.497, 81.61)),
        (-6.751, 1.44, (1.68893, 31.08)),
        (-33.079, d8, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),  # 10
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.6, None),  # 12: stop
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7403341B2/data-13")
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
