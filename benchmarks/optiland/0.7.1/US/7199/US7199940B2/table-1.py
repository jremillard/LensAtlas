"""US7199940B2/table-1: zoom lens, 15 elements, 9.17 to 86.4 mm, f/2.9 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d26, d30
    1: (9.17, 2.9, 3.8, 28.0445, 6.2596, 5.9789, 3.201, 1.02803),
    2: (14.0, 3.2, 10.5769, 21.0041, 4.4013, 10.0029, 3.1976, 1.02601),
    3: (40.0, 4.1, 26.0958, 8.6209, 2.2032, 16.8265, 6.4023, 1.00203),
    4: (86.4, 5.7, 31.7742, 2.1979, 1.6021, 32.7317, 4.6811, 0.951953),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -6.1304e-05, -1.4325e-07, 1.9049e-09, -3.149e-11),
}  # fmt: skip


def rows(d5, d12, d19, d24, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (104.9674, 1.8, (1.84666, 23.78)),  # 1
        (57.77, 6.9, (1.64, 60.09)),
        (-449.0606, 0.1, None),
        (37.6081, 5.5, (1.49782, 82.52)),
        (146.3156, d5, None),  # 5
        (-383.8145, 1.2, (1.834, 37.17)),
        (11.0333, 4.95, None),
        (-27.739, 0.9, (1.816, 46.63)),
        (59.3532, 0.3, None),
        (25.1431, 3.75, (1.84666, 23.78)),  # 10
        (-25.127, 0.9, (1.713, 53.85)),
        (133.1648, d12, None),
        (50.4203, 1.6, (1.62004, 36.26)),
        (19.0995, 3.0, (1.49782, 82.52)),
        (-34.0289, 0.8, None),  # 15
        (INF, 1.8, None),  # 16: stop
        (13.009, 3.6, (1.65844, 50.88)),
        (-16.3853, 2.0, (1.79952, 42.24)),
        (18.9993, d19, None),
        (21.2799, 3.1, (1.76802, 49.23)),  # 20
        (-24.3268, 0.1, None),
        (31.6627, 3.9, (1.48749, 70.24)),
        (-16.2608, 0.9, (1.834, 37.17)),
        (13.1942, d24, None),
        (17.1071, 2.9, (1.48749, 70.24)),  # 25
        (104.4871, d26, None),
        (INF, 1.72, (1.54437, 70.51)),
        (INF, 1.441, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7199940B2/table-1")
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
