"""US7952811B2/embodiment-6: zoom lens, 6 elements, 3.71 to 17.47 mm, f/2.62 to 6.16. Optiland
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
    1: (3.71, 2.62, 17.445, 4.024, 1.9),
    2: (8.0, 3.65, 5.842, 8.666, 2.399),
    3: (17.47, 6.16, 0.997, 20.583, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.8666e-04, -1.24374e-05, 1.16122e-07, -4.53947e-10),
    2: (-0.433318, -3.89404e-04, 6.04487e-05, -2.28709e-06, 1.93496e-08),
    3: (0.196969, -9.03955e-04, 4.4698e-05, -1.32403e-06, 1.5984e-08),
    4: (-0.209914, -6.84772e-04, 2.96321e-05, -1.06849e-06, 1.6105e-08),
    6: (0.0, -1.33518e-03, -7.7668e-05, 1.41643e-06, -6.13783e-07),
    7: (0.0, -3.52216e-05, -9.73671e-05, 5.80603e-06, -8.3659e-07),
    11: (0.0, 1.08094e-03, -7.62916e-05, 3.90179e-06, -1.01998e-07),
    12: (0.0, 2.0218e-03, -1.0859e-04, 4.02578e-06, -9.24378e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.075, (1.85135, 40.1)),  # 1
        (5.554, 2.324, None),
        (10.347, 1.976, (2.00178, 19.3)),
        (20.151, d4, None),
        (INF, 0.0, None),  # 5: stop
        (5.641, 2.2, (1.58913, 61.3)),
        (-13.174, 0.135, None),
        (9.067, 1.284, (1.83481, 42.7)),
        (-11.209, 0.4, (1.69895, 30.1)),
        (3.533, d10, None),  # 10
        (19.958, 1.807, (1.61881, 63.9)),
        (-18.367, d12, None),
        (INF, 0.3, (1.51872, 64.2)),
        (INF, 0.72, None),
        (INF, 0.5, (1.51872, 64.2)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7952811B2/embodiment-6")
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
