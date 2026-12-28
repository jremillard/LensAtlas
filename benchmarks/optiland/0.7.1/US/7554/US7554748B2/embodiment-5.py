"""US7554748B2/embodiment-5: zoom lens, 4 elements, 4.5 to 9 mm, f/2.8 to 4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9
    1: (4.5, 2.8, 4.83, 4.5),
    2: (6.75, 3.8, 1.62, 5.77),
    3: (9.0, 4.6, 0.02, 7.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.83299e-05, 7.62159e-07, 8.57154e-08, 3.54067e-08),
    2: (0.0, -3.5261e-05, -4.26707e-06, -2.12231e-08, -9.57468e-09),
    3: (0.0, -4.83284e-03, -1.01485e-03, 2.20115e-04, -3.75681e-05),
    4: (0.0, -9.2694204e-03, 1.22739e-04, -1.03784e-04, -3.49025e-06),
    8: (0.0, 9.70847e-02, -1.16739e-02, 7.21052e-04, 3.9258e-04),
    9: (0.0, 9.0023e-02, -3.05674e-03, 2.34376e-03, 6.43948e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (8.193, 0.4, (1.6968, 55.41)),  # 1
        (2.919, 1.06, None),
        (5.876, 0.67, (1.58547, 29.91)),
        (8.557, d4, None),
        (INF, 0.02, None),  # 5: stop
        (2.281, 1.19, (1.64049, 60.1)),
        (-8.001, 0.28, None),
        (-1.861, 0.66, (1.58547, 29.91)),
        (-4.882, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-5")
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
