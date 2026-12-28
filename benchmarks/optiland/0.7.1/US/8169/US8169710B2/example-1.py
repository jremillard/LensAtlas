"""US8169710B2/example-1: zoom lens, 7 elements, 4.43 to 25.82 mm, f/2.84 to 8.52. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d8, d11, d13
    1: (4.43, 2.84, 15.1, 0.5, 3.8, 3.011),
    2: (10.69, 2.84, 4.044, 1.552, 5.939, 5.793),
    3: (25.82, 8.52, 0.5, 3.3, 20.322, 4.229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -2.30735e-03, 8.50733e-05, -1.65235e-06, 1.27568e-08),
    2: (-0.556804, -3.3993e-03, 7.35051e-05, 1.27974e-06, -1.34738e-07),
    3: (0.843583, -1.01971e-03, 9.10202e-05, -3.15482e-06, 4.51587e-08),
    4: (0.0, -9.39868e-04, 1.02042e-04, -3.84282e-06, 6.76272e-08),
    5: (0.0, -3.24939e-04, 1.42606e-06, 3.94695e-07, 2.70291e-07),
    7: (0.0, 1.30592e-03, -9.47763e-06, 1.67049e-05, 7.20746e-08),
    11: (0.0, 2.78192e-04, 2.21282e-05, 4.26871e-05, -8.96017e-06),
    12: (0.0, 1.34054e-03, -3.50484e-05, 0.0, 0.0),
    13: (0.0, 1.53529e-03, -4.01066e-05, -5.14937e-08, 0.0),
}  # fmt: skip


def rows(d4, d8, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (12.239, 0.8, (1.76802, 49.24)),  # 1
        (3.532, 2.306, None),
        (8.802, 1.222, (2.00178, 19.3)),
        (12.321, d4, None),
        (4.6, 0.8, (1.92286, 20.88)),  # 5
        (3.844, 1.75, (1.497, 81.61)),
        (-10.87, 0.3, None),
        (INF, d8, None),  # 8: stop
        (6.042, 0.9, (1.6516, 58.4)),
        (-12.043, 0.3, (1.73077, 40.5)),  # 10
        (4.0, d11, None),
        (-275.49, 1.25, (1.68893, 31.16)),
        (-15.0, d13, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.72, None),  # 15
        (INF, 0.5, (1.55671, 58.562)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8169710B2/example-1")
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
