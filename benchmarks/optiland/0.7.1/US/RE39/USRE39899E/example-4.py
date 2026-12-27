"""USRE39899E/example-4: zoom lens, 8 elements, 3.144 to 9.07 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, d2, d7, d8, d13, d15; F/4 is assumed, no result depends on it
    1: (3.144, 4.0, 0.56, 4.78, 3.73, 1.29, 2.838604),
    2: (5.518, 4.0, 3.27, 2.27, 2.4, 2.16, 3.284047),
    3: (9.07, 4.0, 4.59, 0.74, 0.53, 2.95, 4.393608),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-0.218, -1.70776e-03, 3.80242e-06, 6.65158e-07, -2.95559e-08),
    14: (0.0, -5.91729e-04, -4.46239e-05, 1.89881e-05, 0.0),
}  # fmt: skip


def rows(d2, d7, d8, d13, d15):
    """Surfaces 1 to 15: radius, thickness, (index, Abbe number)."""
    return [
        (9.466, 2.06, (1.48749, 70.23)),  # 1
        (325.991, d2, None),
        (19.366, 0.48, (1.84666, 23.78)),
        (3.135, 1.51, None),
        (-7.92, 0.46, (1.48749, 70.23)),  # 5
        (4.42, 1.49, (1.84666, 23.78)),
        (241.864, d7, None),
        (INF, d8, None),  # 8: stop
        (4.925, 1.91, (1.56384, 60.67)),
        (-9.657, 0.07, None),  # 10
        (4.433, 1.64, (1.7725, 49.6)),
        (147.741, 0.4, (1.84666, 23.78)),
        (2.588, d13, None),
        (5.552, 1.4, (1.56384, 60.67)),
        (-26.965, d15, None),  # 15
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("USRE39899E/example-4")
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
