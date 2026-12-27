"""US7636202B2/data-12: zoom lens, 4 elements, 5.358 to 15.669 mm, f/3.33 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d8
    1: (5.358, 3.33, 11.78, 7.78),
    2: (10.585, 4.53, 4.07, 12.15),
    3: (15.669, 5.7, 1.5, 16.51),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.868, 9.04885e-04, 1.0627e-05, 2.60847e-07, 0.0),
    6: (-0.136, -6.47187e-05, -4.94017e-07, 5.38159e-06, -5.22063e-07),
    8: (0.0, 2.69143e-03, 1.32771e-04, -2.74676e-05, -8.1977e-07),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (42.91, 1.05, (1.7432, 49.34)),  # 1
        (3.901, 1.8, None),
        (6.598, 1.74, (2.0033, 28.27)),
        (10.102, d4, None),
        (INF, -0.5, None),  # 5: stop
        (4.005, 4.0, (1.497, 81.61)),
        (-6.224, 1.2, (1.68893, 31.07)),
        (-26.605, d8, None),
        (INF, 0.76, (1.57441, 62.84)),
        (INF, 0.5, None),  # 10
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7636202B2/data-12")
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
