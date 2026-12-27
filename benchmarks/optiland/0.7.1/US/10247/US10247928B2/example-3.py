"""US10247928B2/example-3: zoom lens, 11 elements, 3.45 to 12.83 mm, f/1.86 to 3.92. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d22
    1: (3.45, 1.86, 47.595, 22.93, 1.0, 1.3, 3.36),
    2: (8.28, 3.1, None, 11.36, 3.28, 11.67, 2.28),
    3: (19.89, 4.36, None, 2.45, 12.22, 12.62, 1.3),
    4: (5.34, 2.42, None, 16.89, 1.78, 7.16, 2.76),
    5: (12.83, 3.92, None, 6.53, 6.25, 13.98, 1.82),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -6.27987e-04, 2.29887e-05, -2.50381e-07, 1.1038e-09),
    4: (0.0, -7.39446e-04, 2.69435e-05, -2.21961e-07, 0.0),
    10: (0.0, -8.41576e-05, 2.38072e-07, 0.0, 0.0),
    11: (0.0, 1.22495e-04, 0.0, 0.0, 0.0),
    21: (0.0, -4.44454e-04, 1.08826e-05, -2.50964e-07, 0.0),
    22: (0.0, 3.48192e-04, 5.54072e-06, -1.85546e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d22):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (25.027, 1.0, (1.7432, 49.34)),  # 1
        (8.213, 2.38, None),
        (16.042, 1.2, (1.7432, 49.34)),
        (10.142, 2.58, None),
        (-43.157, 0.5, (1.66672, 48.32)),  # 5
        (15.463, 0.3, None),
        (13.383, 2.01, (1.94595, 17.98)),
        (40.651, d8, None),
        (INF, 0.0, None),  # 9: stop
        (13.211, 2.1, (1.8061, 40.92)),  # 10
        (-29.319, 1.99, None),
        (100.204, 0.5, (1.84666, 23.78)),
        (8.271, 3.65, (1.497, 81.54)),
        (-10.835, d14, None),
        (-56.749, 0.5, (1.497, 81.54)),  # 15
        (10.099, d16, None),
        (9.853, 1.68, (1.72916, 54.68)),
        (29.167, 1.33, None),
        (-10.593, 0.5, (1.5927, 35.31)),
        (11.429, 0.78, None),  # 20
        (15.172, 3.36, (1.8061, 40.92)),
        (-7.758, d22, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 25
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10247928B2/example-3")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
