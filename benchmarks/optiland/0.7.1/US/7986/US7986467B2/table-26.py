"""US7986467B2/table-26: zoom lens, 6 elements, 3.71 to 10.56 mm, f/2.87 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12, d14
    1: (3.71, 2.87, 1.1, 7.37, 1.8, 1.9),
    2: (6.26, 4.1, 2.01, 3.56, 5.29, 1.3),
    3: (10.56, 5.85, 1.1, 0.6, 9.47, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.921e-04, -4.164e-05, 8.401e-06, 0.0),
    6: (0.0, -3.607e-04, -1.05e-04, 2.26e-05, -6.997e-07),
    7: (0.0, 1.597e-03, -2.319e-04, 5.337e-05, -3.922e-06),
    9: (0.0, -2.935e-03, -3.24e-04, 1.419e-06, -7.652e-05),
    10: (0.0, 1.661e-02, -3.115e-03, -2.867e-05, 0.0),
    12: (0.0, -5.934e-03, 2.337e-03, 4.133e-03, -1.409e-03),
    14: (0.0, 9.945e-03, -5.724e-04, 4.373e-05, 5.696e-08),
}  # fmt: skip


def rows(d6, d8, d12, d14):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-22.972, 0.6, (1.834, 37.3)),  # 1: stop
        (10.299, 1.02, None),
        (INF, 5.8, (1.834, 37.3)),
        (INF, 0.2, None),
        (10.513, 1.26, (1.583, 30)),  # 5
        (-43.696, d6, None),
        (12.985, 0.5, (1.53, 55.8)),
        (5.577, d8, None),
        (2.797, 1.76, (1.694, 53.2)),
        (-4.325, 0.2, None),  # 10
        (-16.473, 1.4, (2.082, 30.1)),
        (2.684, d12, None),
        (-118.303, 1.69, (1.53, 55.8)),
        (-3.45, d14, None),
        (INF, 0.5, (1.517, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-26")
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
