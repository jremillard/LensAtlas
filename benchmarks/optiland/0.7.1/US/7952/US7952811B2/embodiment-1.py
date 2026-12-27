"""US7952811B2/embodiment-1: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.84 to 6.08. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (3.71, 2.84, 15.085, 3.035, 2.49),
    2: (7.95, 4.09, 5.7, 8.621, 2.394),
    3: (17.47, 6.08, 1.3, 20.568, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.30795e-03, -2.74563e-05, 2.83298e-07, -1.27146e-09),
    2: (0.0, -4.02309e-04, 9.7618e-05, -2.97293e-06, 1.46066e-08),
    3: (0.0, -1.44319e-03, 5.76486e-05, -1.55041e-06, 1.95053e-08),
    4: (0.0, -7.41809e-04, 2.34737e-05, -7.37123e-07, 1.41276e-08),
    6: (-2.57694, -7.01226e-04, -2.32219e-04, -6.79299e-07, -4.17015e-06),
    7: (4.18532, -3.76244e-04, -1.41281e-04, -1.88899e-05, -1.03773e-07),
    11: (0.0, 6.20887e-04, -5.12367e-05, 2.76052e-06, -6.57107e-08),
    12: (0.0, 1.35562e-03, -8.32716e-05, 3.75398e-06, -7.77118e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-21.176, 1.1, (1.85135, 40.1)),  # 1
        (6.371, 1.591, None),
        (7.316, 1.812, (2.0017, 20.6)),
        (13.417, d4, None),
        (INF, 0.5, None),  # 5: stop
        (5.619, 1.934, (1.62263, 58.2)),
        (-9.097, 0.166, None),
        (9.907, 1.2, (1.83481, 42.7)),
        (-22.955, 0.4, (1.72825, 28.3)),
        (3.365, d10, None),  # 10
        (72.285, 1.809, (1.6935, 53.2)),
        (-11.429, d12, None),
        (INF, 0.3, (1.51872, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.51872, 64.2)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7952811B2/embodiment-1")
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
