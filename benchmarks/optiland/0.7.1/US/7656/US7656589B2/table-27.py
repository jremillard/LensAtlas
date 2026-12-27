"""US7656589B2/table-27: zoom lens, 11 elements, 4.7 to 45.02 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d11, d17, d19, d23; F/4 is assumed, no result depends on it
    1: (4.7, 4.0, 0.7, 20.0, 7.151, 0.98, 0.877333),
    2: (14.53, 4.0, 7.776, 7.722, 11.985, 8.995, 0.847602),
    3: (45.02, 4.0, 17.183, 0.914, 16.021, 10.24, 0.878617),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.71e-04, 7.89e-06, -2.84e-07, 4.82e-09),
    15: (0.0, -4.24e-04, -7.49e-06, -2.33e-07, -1.23e-09),
    18: (0.0, -3.96e-05, 1.92e-06, -9.87e-08, 1.68e-09),
}  # fmt: skip


def rows(d5, d11, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (36.564, 0.9, (1.84666, 23.8)),  # 1
        (21.94, 3.7, (1.48749, 70.4)),
        (2505.637, 0.15, None),
        (24.279, 2.7, (1.7725, 49.6)),
        (103.342, d5, None),  # 5
        (165.901, 0.63, (1.83481, 42.7)),
        (5.757, 3.131, None),
        (-11.201, 0.72, (1.60602, 57.5)),
        (23.015, 0.308, None),
        (19.37, 1.5, (1.84666, 23.8)),  # 10
        (-33.544, d11, None),  # 11: stop
        (INF, 0.9, None),
        (8.412, 1.94, (1.8061, 40.7)),
        (563.015, 1.884, None),
        (10.255, 2.0, (1.66547, 55.2)),  # 15
        (-9.712, 0.58, (1.80518, 25.5)),
        (6.318, d17, None),
        (10.579, 1.6, (1.51835, 70.4)),
        (42.609, d19, None),
        (7.558, 2.0, (1.48749, 70.4)),  # 20
        (33.375, 2.229, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-27")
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
