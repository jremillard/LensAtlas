"""US7554748B2/embodiment-7: zoom lens, 4 elements, 4.5 to 9 mm, f/3 to 4.6. Optiland 0.7.1.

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
    1: (4.5, 3.0, 6.22, 4.8),
    2: (6.75, 3.8, 2.41, 6.15),
    3: (9.0, 4.6, 0.5, 7.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.19933e-03, -2.49558e-04, 6.71258e-06, -8.10186e-08),
    2: (0.0, 1.61539e-03, 4.29429e-04, -4.58978e-05, 4.97554e-07),
    3: (0.0, -3.53969e-03, -1.16457e-05, 8.40477e-06, -7.75956e-06),
    4: (0.0, -3.06872e-03, 9.66119e-05, -7.04784e-05, -2.85672e-08),
    6: (0.0, -4.24336e-03, 7.89428e-05, -2.75614e-04, -3.7707e-05),
    7: (0.0, -1.74456e-03, 2.61533e-03, -7.06689e-04, 4.28416e-05),
    8: (0.0, 4.82285e-02, -5.06084e-03, 4.1562e-04, -9.34468e-05),
    9: (0.0, 5.70729e-02, 4.22784e-04, 1.35352e-03, 1.28561e-04),
}  # fmt: skip


def rows(d4, d9):
    """Surfaces 1 to 11: radius, thickness, (index, Abbe number)."""
    return [
        (-18011.02, 0.4, (1.65844, 50.88)),  # 1
        (3.408, 1.04, None),
        (4.473, 0.823, (1.65446, 33.65)),
        (8.756, d4, None),
        (INF, 0.5, None),  # 5: stop
        (2.329, 1.38, (1.60738, 56.65)),
        (-8.277, 0.36, None),
        (-3.342, 0.65, (1.80518, 25.39)),
        (-22.767, d9, None),
        (INF, 0.4, (1.52308, 58.57)),  # 10
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7554748B2/embodiment-7")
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
