"""US7333274B2/example-3: zoom lens, 8 elements, 6.077 to 17.355 mm, f/1.84 to 2.24. Optiland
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

POSITIONS = {  # focal length, F-number, d2, d8, d14, d16
    1: (6.077, 1.84, 1.0, 14.52, 3.75, 3.28),
    2: (10.502, 2.05, 7.48, 5.69, 4.43, 5.18),
    3: (17.355, 2.24, 16.09, 1.64, 7.16, 6.19),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.338, -1.6776e-04, -1.01067e-06, -1.54472e-07, 0.0),
    11: (-14.065, -1.47944e-04, -1.16748e-06, -1.26121e-07, 0.0),
    15: (2.162, -1.39058e-04, -9.02918e-08, 6.40694e-08, -1.98927e-09),
    16: (-38.549, 1.29933e-04, 8.03738e-07, 1.70648e-07, -2.88993e-09),
}  # fmt: skip


def rows(d2, d8, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (23.793, 4.8, (1.48749, 70.23)),  # 1
        (172.819, d2, None),
        (28.34, 1.3, (1.90366, 31.31)),
        (7.773, 3.48, None),
        (-78.545, 1.0, (1.816, 46.62)),  # 5
        (15.477, 1.54, None),
        (15.956, 2.6, (1.92286, 18.9)),
        (73.792, d8, None),
        (INF, 1.0, None),  # 9: stop
        (12.637, 3.0, (1.8061, 40.73)),  # 10
        (-33.558, 0.3, None),
        (9.979, 3.3, (1.7725, 49.6)),
        (-102.518, 0.9, (1.92286, 18.9)),
        (5.866, d14, None),
        (12.579, 3.0, (1.81474, 37.03)),  # 15
        (-79.82, d16, None),
        (INF, 0.95, (1.54771, 62.84)),
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 1.01, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7333274B2/example-3")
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
