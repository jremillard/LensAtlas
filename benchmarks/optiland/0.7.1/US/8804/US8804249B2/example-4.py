"""US8804249B2/example-4: zoom lens, 10 elements, 4.7 to 18.14 mm, f/1.85 to 2.74. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d17, d19
    1: (4.7, 1.85, 0.3, 16.02, 2.6, 4.18),
    2: (8.8, 2.2, 4.19, 6.77, 4.12, 5.71),
    3: (18.14, 2.74, 11.04, 1.0, 6.81, 7.64),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.59888e-04, -5.49558e-06, 0.0),
    12: (0.0, 3.38578e-04, -7.18624e-06, 1.68226e-07),
    17: (0.0, -1.7679e-04, 5.4367e-06, 0.0),
    18: (0.0, -1.49136e-04, 1.75767e-06, 0.0),
}  # fmt: skip


def rows(d3, d9, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (31.973, 0.8, (1.92286, 18.9)),  # 1
        (22.117, 2.32, (1.83481, 42.71)),
        (1672.968, d3, None),
        (104.014, 0.4, (1.883, 40.76)),
        (6.725, 3.47, None),  # 5
        (-27.333, 0.4, (1.91082, 35.25)),
        (27.766, 0.2, None),
        (15.706, 1.76, (1.92286, 18.9)),
        (-110.264, d9, None),
        (INF, 0.1, None),  # 10: stop
        (6.684, 1.97, (1.7432, 49.29)),
        (-67.29, 0.15, None),
        (10.215, 1.41, (1.883, 40.76)),
        (67.982, 0.4, (1.8081, 22.76)),
        (4.668, 1.52, None),  # 15
        (-22.324, 1.13, (1.497, 81.54)),
        (-9.783, d17, None),
        (10.621, 1.21, (1.52542, 55.78)),
        (32.348, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8804249B2/example-4")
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
