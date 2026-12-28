"""US8154806B2/embodiment-2: zoom lens, 10 elements, 6.2 to 52.01 mm, f/2.86 to 5.92. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d3, d7, d11, d19, d21, d25
    1: (6.2, 2.86, 0.6, 3.42, 18.45, 5.81, 5.58, 0.14268),
    2: (11.87, 4.24, 3.57, 4.77, 8.99, 15.13, 4.37, 0.145637),
    3: (52.01, 5.92, 19.47, 0.9, 1.07, 27.82, 3.47, 0.100447),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.00147318, -2.76172e-06, 1.65539e-08, -2.04516e-10, 7.68381e-13),
    8: (-6.65199, 5.51647e-05, 3.24022e-06, -1.86697e-07, 3.36903e-09),
    13: (1.49601, -2.91442e-04, -2.01215e-06, -7.61092e-08, 1.12157e-09),
    20: (-23.0773, -2.61671e-05, 4.44146e-06, 6.0986e-08, -6.83702e-09),
}  # fmt: skip


def rows(d3, d7, d11, d19, d21, d25):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (33.406, 0.1, (1.62524, 25.2)),  # 1
        (19.497, 4.26, (1.8352, 53)),
        (109.277, d3, None),
        (44.993, 0.95, (1.8275, 51.5)),
        (8.74, 4.0, None),  # 5
        (INF, 11.5, (2.0033, 28.3)),
        (INF, d7, None),
        (-25.448, 1.35, (1.56732, 42.8)),
        (13.094, 0.41, None),
        (16.345, 1.48, (1.92286, 18.9)),  # 10
        (61.229, d11, None),
        (INF, 0.65, None),  # 12: stop
        (10.883, 2.09, (1.48749, 70.2)),
        (-31.344, 0.1, None),
        (6.228, 3.17, (1.48749, 70.2)),  # 15
        (11.707, 0.6, (2.0033, 28.3)),
        (5.148, 2.35, None),
        (9.889, 1.26, (1.48749, 70.2)),
        (54.982, d19, None),
        (29.723, 2.08, (1.48749, 70.2)),  # 20
        (-23.965, d21, None),
        (INF, 0.6, (1.51633, 64.1)),
        (INF, 0.9, None),
        (INF, 0.4, (1.51633, 64.1)),
        (INF, d25, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8154806B2/embodiment-2")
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
