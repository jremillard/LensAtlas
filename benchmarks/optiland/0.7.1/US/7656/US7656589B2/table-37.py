"""US7656589B2/table-37: zoom lens, 12 elements, 4.78 to 45.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d5, d10, d16, d19, d23; F/4 is assumed, no result depends on it
    1: (4.78, 4.0, 0.7, 14.748, 3.709, 3.375, 0.882793),
    2: (22.99, 4.0, 15.584, 2.626, 8.516, 9.593, 0.897064),
    3: (45.95, 4.0, 22.899, 0.8, 12.142, 5.52, 0.910291),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.0, -3.17e-04, 4.29e-07, -7.98e-09, -3.44e-08),
    10: (-1.0, -1.83e-04, -4.49e-06, 1.14e-07, -1.15e-08),
    14: (-1.0, -1.13e-03, 1.66e-06, -1e-05, 6.05e-07),
    20: (-1.0, -1.01e-04, -2.97e-05, -1.49e-06, 7.65e-08),
    21: (-1.0, 7.77e-04, -1.31e-04, 3.06e-06, 0.0),
}  # fmt: skip


def rows(d5, d10, d16, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (49.112, 0.9, (1.84666, 23.8)),  # 1
        (29.475, 3.614, (1.497, 81.6)),
        (-133.344, 0.15, None),
        (23.102, 2.43, (1.72916, 54.7)),
        (47.607, d5, None),  # 5
        (87.187, 1.0, (1.8047, 41)),
        (4.589, 3.274, None),
        (-12.275, 0.7, (1.48749, 70.4)),
        (24.918, 1.676, (1.9982, 20.6)),
        (-43.867, d10, None),  # 10: stop
        (INF, 0.7, None),
        (5.348, 2.132, (1.497, 81.6)),
        (2000.0, 1.717, None),
        (13.426, 1.2, (1.80359, 40.8)),
        (-2000.0, 0.6, (1.84666, 23.8)),  # 15
        (8.914, d16, None),
        (15.17, 2.4, (1.48749, 70.4)),
        (-17.216, 0.67, (1.84666, 23.8)),
        (-28.127, d19, None),
        (50.051, 1.5, (1.5168, 64.2)),  # 20
        (-56.014, 1.324, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7656589B2/table-37")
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
