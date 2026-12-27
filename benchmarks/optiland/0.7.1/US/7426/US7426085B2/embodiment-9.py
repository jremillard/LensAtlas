"""US7426085B2/embodiment-9: zoom lens, 12 elements, 5.6 to 55.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26; F/4 is assumed, no result depends on it
    1: (5.6, 4.0, 0.6, 20.574, 6.68, 8.857, 1.092654),
    2: (17.79, 4.0, 10.26, 8.417, 9.145, 18.55, 1.079633),
    3: (55.95, 4.0, 19.46, 2.1, 16.903, 17.109, 1.107141),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -1.06522e-04, -1.91684e-06, 1.28833e-07, -5.4428e-09),
    15: (0.0, -8.60597e-05, -4.99882e-07, 2.58698e-08, -8.97107e-10),
    20: (0.0, -9.69197e-05, 1.54946e-08, -1.34116e-08, 2.86781e-10),
}  # fmt: skip


def rows(d5, d13, d19, d21, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (34.306, 1.0, (1.84666, 23.78)),  # 1
        (23.123, 4.6, (1.497, 81.61)),
        (INF, 0.15, None),
        (29.072, 2.9, (1.7725, 49.65)),
        (100.377, d5, None),  # 5
        (100.377, 0.65, (1.835, 42.97)),
        (6.648, 2.494, None),
        (INF, 9.0, (1.62299, 58.11)),
        (INF, 0.508, None),
        (-20.073, 0.72, (1.58913, 61.24)),  # 10
        (16.959, 0.485, None),
        (86.423, 2.0, (2.0017, 20.65)),
        (-32.952, d13, None),  # 13: stop
        (INF, 1.8, None),
        (11.148, 2.0, (1.74993, 45.37)),  # 15
        (-74.815, 2.971, None),
        (11.301, 1.8, (1.6516, 58.44)),
        (-29.458, 0.6, (1.78472, 25.72)),
        (6.79, d19, None),
        (10.397, 1.8, (1.5145, 63.05)),  # 20
        (23.685, d21, None),
        (13.408, 2.15, (1.6968, 55.48)),
        (-13.408, 0.6, (1.7552, 27.52)),
        (-42.027, 0.5, None),
        (INF, 0.9, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7426085B2/embodiment-9")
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
