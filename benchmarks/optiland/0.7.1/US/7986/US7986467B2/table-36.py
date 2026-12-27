"""US7986467B2/table-36: zoom lens, 6 elements, 4 to 11.44 mm, f/2.87 to 5.57. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d6, d10
    1: (4.0, 2.87, 1.1, 7.59, 2.92),
    2: (6.76, 3.9, 2.92, 3.04, 5.65),
    3: (11.44, 5.57, 1.1, 0.5, 10.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.375e-03, 1.819e-05, -1.026e-06, 3.149e-08),
    4: (0.0, 6.924e-04, -1.33e-05, 6.783e-06, -3.354e-07),
    5: (0.0, 5.779e-04, -2.706e-06, 7.164e-06, -9.649e-07),
    7: (0.0, -2.315e-03, -1.005e-04, -2.705e-05, -7.607e-06),
    8: (0.0, 7.246e-03, -8.24e-04, -4.576e-06, 0.0),
    10: (0.0, -4.549e-03, 2.868e-04, 2.083e-03, -7.688e-04),
    12: (0.0, 9.774e-03, 1.915e-04, -9.031e-05, 1.242e-05),
}  # fmt: skip


def rows(d4, d6, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-6.7, 5.7, (1.834, 37.3)),  # 1: stop
        (INF, 0.2, None),
        (15.381, 1.28, (1.583, 30)),
        (-14.529, d4, None),
        (-5.426, 0.5, (1.53, 55.8)),  # 5
        (-17.386, d6, None),
        (3.407, 1.72, (1.743, 49.3)),
        (-6.164, 0.39, None),
        (-760.084, 1.4, (1.821, 24.1)),
        (2.202, d10, None),  # 10
        (-18.25, 1.8, (1.53, 55.8)),
        (-3.069, 1.1, None),
        (INF, 0.5, (1.517, 64.2)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-36")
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
