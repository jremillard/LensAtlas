"""US7164541B2/example-2-5: zoom lens, 12 elements, 5.8 to 17.3 mm, f/2.81 to 4.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d11, d19, d21; F/4 is assumed, no result depends on it
    1: (5.8, 2.81, 1.2, 10.5, 6.02, 2.0, 3.310427),
    2: (11.6, 4.0, 8.3, 3.4, 3.39, 2.49, 5.437871),
    3: (17.3, 4.2, 10.7, 1.0, 1.0, 2.27, 8.034235),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 5.23322e-05, -1.06487e-06, 1.53041e-08, -1.05107e-10),
    12: (0.0, -2.36271e-04, 8.22279e-07, -2.66532e-08, 1.51637e-10),
    20: (0.0, -2.13837e-04, 1.02617e-05, -4.96891e-07, 1.33335e-08),
}  # fmt: skip


def rows(d5, d10, d11, d19, d21):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (120.0, 1.0, (1.84666, 23.78)),  # 1
        (47.947, 3.47, (1.7725, 49.62)),
        (777.8, 0.1, None),
        (25.0, 3.4, (1.62041, 60.34)),
        (80.692, d5, None),  # 5
        (47.194, 1.0, (1.71736, 29.5)),
        (5.735, 3.8, None),
        (-15.615, 1.0, (1.5168, 64.2)),
        (7.676, 3.03, (1.7552, 27.53)),
        (-591.0, d10, None),  # 10
        (INF, d11, None),  # 11: stop
        (10.48, 3.64, (1.62041, 60.34)),
        (-19.154, 0.1, None),
        (11.513, 0.8, (1.71736, 29.5)),
        (7.087, 4.89, (1.5168, 64.2)),  # 15
        (-27.0, 0.8, (1.7552, 27.53)),
        (6.348, 0.5, None),
        (9.108, 2.4, (1.48749, 70.44)),
        (-130.567, d19, None),
        (11.607, 2.04, (1.60342, 38.01)),  # 20
        (30.0, d21, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7164541B2/example-2-5")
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
