"""US10185131B2/example-5: zoom lens, 10 elements, 14.28 to 41.24 mm, f/3.83 to 6.29. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.28, 3.83, 41.675, 16.17, 4.34, 1.99),
    2: (24.27, 4.99, None, 6.58, 4.19, 8.3),
    3: (41.24, 6.29, None, 0.7, 4.37, 18.39),
}

ASPHERES = {  # surface: K, A4, A6
    7: (-1.197, 3.41103e-05, 1.74365e-07),
    8: (0.0, 4.42108e-05, 0.0),
    16: (0.0, -1.1016e-04, -7.45198e-07),
    19: (0.0, -1.84016e-04, 1.79808e-07),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (35.385, 0.9, (1.83481, 42.71)),  # 1
        (12.341, 5.74, None),
        (-25.77, 0.8, (1.816, 46.62)),
        (-51.77, 0.3, None),
        (23.925, 1.68, (1.92286, 18.9)),  # 5
        (40.0, d6, None),
        (12.836, 3.06, (1.6935, 53.21)),
        (-50.586, 1.0, None),
        (INF, 1.0, None),  # 9: stop
        (14.521, 1.71, (1.56732, 42.82)),  # 10
        (-24.798, 1.26, (1.84666, 23.78)),
        (15.438, 2.36, None),
        (41.575, 1.0, (1.883, 40.76)),
        (8.78, 2.32, (1.57501, 41.5)),
        (-14.868, d15, None),  # 15
        (-25.316, 1.23, (1.63493, 23.9)),
        (-15.397, 2.0, None),
        (-8.948, 1.0, (1.53071, 55.69)),
        (3523.421, d19, None),
        (INF, 4.0, (1.51633, 64.14)),  # 20
        (INF, 2.1, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10185131B2/example-5")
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
