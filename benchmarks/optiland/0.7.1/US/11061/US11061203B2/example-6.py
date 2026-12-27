"""US11061203B2/example-6: zoom lens, 12 elements, 12.11 to 47.24 mm, f/1.75 to 4.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d15, d17, d22
    1: (12.11, 1.75, 47.41, 2.65, 3.73, 7.97),
    2: (23.53, 2.69, 25.32, 11.76, 22.08, 2.6),
    3: (47.24, 4.09, 3.22, 39.21, 15.0, 4.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -7.99083e-06, 1.03604e-09, 0.0, 0.0, 0.0),
    9: (1.77314, 5.12885e-06, -1.32177e-09, 7.51745e-11, -4.54528e-13, 1.11736e-15),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (170.927, 2.0, (1.83481, 42.7)),  # 1
        (20.21, 12.74, None),
        (-37.896, 1.5, (1.48749, 70.2)),
        (756.871, 0.7, None),
        (57.38, 2.57, (1.89286, 20.4)),  # 5
        (232.102, d6, None),
        (INF, 0.92, None),  # 7: stop
        (46.046, 5.96, (1.58313, 59.4)),
        (-48.603, 0.81, None),
        (17.251, 6.08, (1.497, 81.5)),  # 10
        (140.072, 1.0, (1.51742, 52.4)),
        (15.187, 2.83, None),
        (77.238, 0.9, (1.90366, 31.3)),
        (22.829, 5.25, (1.497, 81.5)),
        (-28.874, d15, None),  # 15
        (-54.799, 0.8, (1.497, 81.5)),
        (43.84, d17, None),
        (23.876, 6.95, (1.83481, 42.7)),
        (191.056, 1.2, (1.68893, 31.1)),
        (17.365, 1.62, None),  # 20
        (23.626, 6.27, (1.497, 81.5)),
        (-60.902, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 5.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US11061203B2/example-6")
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
