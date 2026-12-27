"""US7986467B2/table-33: zoom lens, 6 elements, 4 to 11.43 mm, f/2.87 to 5.51. Optiland 0.7.1.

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
    1: (4.0, 2.87, 1.1, 7.37, 3.27),
    2: (6.76, 3.84, 2.85, 3.08, 5.81),
    3: (11.43, 5.51, 1.1, 0.5, 10.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.039e-03, -8.887e-07, -3.715e-07, 2.088e-08),
    4: (0.0, 1.239e-03, -3.43e-05, 6.164e-06, -2.354e-07),
    5: (0.0, 9.231e-04, -1.546e-05, 7.963e-06, -8.595e-07),
    7: (0.0, -3.313e-03, 1.181e-05, -8.27e-05, 6.114e-06),
    8: (0.0, 9.738e-03, -1.24e-03, 9.281e-05, 0.0),
    10: (0.0, -1.049e-02, 1.307e-03, 7.891e-04, -5.764e-04),
    12: (0.0, 1.012e-02, 3.173e-04, -1.23e-04, 1.883e-05),
}  # fmt: skip


def rows(d4, d6, d10):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-6.181, 5.7, (1.834, 37.3)),  # 1: stop
        (INF, 0.2, None),
        (9.818, 1.36, (1.583, 30)),
        (-16.846, d4, None),
        (-4.911, 0.5, (1.53, 55.8)),  # 5
        (-21.318, d6, None),
        (3.307, 1.66, (1.583, 59.5)),
        (-5.118, 0.4, None),
        (8.392, 1.4, (1.821, 24.1)),
        (2.052, d10, None),  # 10
        (-8.646, 1.64, (1.53, 55.8)),
        (-2.915, 1.1, None),
        (INF, 0.5, (1.517, 64.2)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7986467B2/table-33")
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
