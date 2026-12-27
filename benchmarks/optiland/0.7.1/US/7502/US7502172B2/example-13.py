"""US7502172B2/example-13: zoom lens, 6 elements, 6.58 to 31.16 mm, f/2.92 to 8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d2, d9, d11
    1: (6.58, 2.92, 18.81, 2.44, 2.88),
    2: (13.77, 4.6, 7.94, 8.75, 2.13),
    3: (31.16, 8.0, 1.22, 21.19, 2.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-4.252, 4.46874e-04, -3.21208e-06, -1.25897e-08, 1.39474e-10),
    2: (-473170157.333, 7.68713e-04, -4.88083e-06, 1.15119e-07, -2.11027e-09),
    3: (-0.321, 1.92387e-04, -1.64944e-05, 8.18573e-06, 0.0),
    4: (-17580.141, 2.40113e-04, 5.33829e-05, 5.75258e-06, 0.0),
    11: (-3.213, -8.34348e-04, 1.29221e-05, -5.0065e-07, 8.93581e-09),
    12: (-22.737, -2.69634e-03, 9.8973e-05, 8.97548e-07, -3.19078e-07),
    13: (-160.409, -1.91887e-03, 6.30689e-05, 3.1846e-06, -3.24049e-07),
}  # fmt: skip


def rows(d2, d9, d11):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-9.55, 0.9, (1.497, 81.54)),  # 1
        (7436.537, d2, None),
        (6.077, 1.52, (1.8061, 40.92)),
        (-150.366, 0.1, None),
        (6.526, 1.36, (1.48749, 70.23)),  # 5
        (37.335, 0.1, None),
        (INF, 0.1, None),  # 7: stop
        (24.486, 1.12, (1.84666, 23.78)),
        (3.563, d9, None),
        (-23.541, 2.36, (1.52542, 55.78)),  # 10
        (-5.492, d11, None),
        (-7.93, 1.0, (1.52542, 55.78)),
        (-12.641, 0.13, None),
        (INF, 0.4, (1.54771, 62.84)),
        (INF, 0.2, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7502172B2/example-13")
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
