"""US7986467B2/table-10: zoom lens, 6 elements, 3.71 to 10.57 mm, f/2.86 to 5.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d8, d12
    1: (3.71, 2.86, 1.1, 7.17, 2.93),
    2: (6.25, 3.69, 2.97, 3.26, 4.98),
    3: (10.57, 5.47, 1.25, 0.6, 9.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.528e-04, -6.44e-05, 3.741e-06, 0.0),
    6: (0.0, -3.431e-04, -5.939e-05, 6.659e-06, -2.066e-07),
    7: (0.0, 8.612e-04, 1.061e-05, 4.841e-06, -1.473e-06),
    9: (0.0, -3.892e-03, -1.514e-04, -3.825e-05, -8.622e-06),
    10: (0.0, 9.612e-03, -1.028e-03, 2.013e-05, 0.0),
    12: (0.0, -4.481e-03, 2.814e-05, 2.471e-03, -8.527e-04),
    14: (0.0, 8.001e-03, -7.89e-04, 1.0624e-04, -3.293e-06),
}  # fmt: skip


def rows(d6, d8, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (38.844, 0.6, (2.082, 30.1)),  # 1: stop
        (6.904, 1.26, None),
        (INF, 5.5, (1.834, 37.3)),
        (INF, 0.2, None),
        (19.005, 1.55, (1.583, 30)),  # 5
        (-7.974, d6, None),
        (-5.572, 0.5, (1.53, 55.8)),
        (36.961, d8, None),
        (3.088, 1.71, (1.583, 59.5)),
        (-4.841, 0.4, None),  # 10
        (13.115, 1.4, (1.821, 24.1)),
        (2.218, d12, None),
        (-8.473, 1.54, (1.53, 55.8)),
        (-3.322, 1.14, None),
        (INF, 0.5, (1.517, 64.2)),  # 15
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-10")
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
