"""US7508592B2/example-2: zoom lens, 16 elements, 24.78 to 67.7 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d14, d20, d25, d28
    1: (24.78, 2.91, 47.46, 1.35, 16.24, 1.4, 41.8794),
    2: (51.92, 2.91, 9.09, 19.1, 6.48, 14.23, 41.8381),
    3: (67.7, 2.91, 1.87, 26.58, 1.6, 23.79, 41.9064),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    2: (-1.1438, 3.8749e-06, -2.261e-10, 6.0954e-12, -8.9785e-15, 6.529e-18),
    7: (-1.4588, -2.4347e-07, -1.2907e-10, 1.7953e-12, -1.973e-15, 0.0),
    25: (12.3795, 3.3574e-06, 3.1407e-09, -8.1398e-12, 1.4058e-14, 0.0),
}


def rows(d6, d14, d20, d25, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (125.62, 3.2, (1.744429, 49.52)),  # 1
        (26.88, 14.95, None),
        (-140, 2.2, (1.618, 63.33)),
        (164.53, 0.2, None),
        (53.97, 4.0, (1.84666, 23.78)),  # 5
        (75.6, d6, None),
        (59.74, 0.1, (1.55389, 38.09)),
        (62.41, 5.0, (1.772499, 49.6)),
        (-762.32, 6.0, None),
        (113.72, 1.5, (1.761821, 26.52)),  # 10
        (30.03, 8.3, (1.49782, 82.56)),
        (-315.2, 7.35, None),
        (60.55, 4.84, (1.882997, 40.76)),
        (-474.6, d14, None),
        (INF, 1.65, None),  # 15: stop
        (-1292.82, 3.05, (1.84666, 23.78)),
        (-36.86, 1.15, (1.729157, 54.68)),
        (54.86, 3.3, None),
        (-39.1, 1.15, (1.729157, 54.68)),
        (-139.4, d20, None),  # 20
        (285.08, 1.2, (1.805181, 25.42)),
        (46.73, 7.11, (1.49782, 82.56)),
        (-32.76, 0.2, None),
        (508.57, 2.8, (1.51633, 64.14)),
        (-127.81, d25, None),  # 25
        (39.24, 5.05, (1.49782, 82.56)),
        (599.11, 1.4, (1.805181, 25.42)),
        (74.82, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7508592B2/example-2")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
