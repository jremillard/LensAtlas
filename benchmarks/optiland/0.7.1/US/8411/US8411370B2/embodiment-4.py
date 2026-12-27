"""US8411370B2/embodiment-4: zoom lens, 11 elements, 4.81 to 58.18 mm, f/2.88 to 4.97. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d5, d11, d17, d20
    1: (4.81, 2.88, 0.35, 11.4, 5.132, 5.143),
    2: (16.51, 3.82, 10.674, 3.55, 8.251, 10.122),
    3: (58.18, 4.97, 19.6, 0.4, 20.563, 5.213),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0187205, 1.55504e-03, -7.29196e-05, 1.28058e-06, -8.31451e-09),
    7: (0.0, 1.30772e-03, 2.8629e-05, 2.31795e-06, -2.93456e-07),
    10: (1.73116, -1.97692e-03, 9.62052e-05, -4.82959e-06, 0.0),
    11: (0.0, -1.27685e-03, 7.6171e-05, -4.13526e-06, 6.38951e-08),
    13: (0.0, -5.18358e-04, -2.58894e-06, -4.16072e-07, 0.0),
    18: (0.0, -1.8297e-05, 4.13564e-06, -1.76244e-07, 3.16433e-09),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (47.073, 0.7, (1.92286, 20.88)),  # 1
        (28.018, 2.398, (1.59282, 68.624)),
        (-500.0, 0.15, None),
        (22.134, 2.002, (1.72916, 54.674)),
        (63.245, d5, None),  # 5
        (1000.0, 0.4, (1.8208, 42.706)),
        (5.502, 2.444, None),
        (-22.051, 0.45, (1.7725, 49.624)),
        (9.913, 0.2, None),
        (8.13, 1.32, (2.0017, 19.324)),  # 10
        (26.075, d11, None),
        (INF, 0.0, None),  # 12: stop
        (5.5, 2.3, (1.73077, 40.501)),
        (14.257, 1.2, (1.92286, 20.88)),
        (5.486, 0.332, None),  # 15
        (11.781, 1.45, (1.618, 63.39)),
        (-11.781, d17, None),
        (14.0, 2.75, (1.59201, 67.023)),
        (-11.593, 0.403, (1.834, 37.345)),
        (-35.51, d20, None),  # 20
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8411370B2/embodiment-4")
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
