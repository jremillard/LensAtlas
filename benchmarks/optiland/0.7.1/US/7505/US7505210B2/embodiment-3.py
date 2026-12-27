"""US7505210B2/embodiment-3: zoom lens, 12 elements, 6.899 to 33.696 mm, f/3.6 to 3.94. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d8, d13, d19, d22, d24
    1: (6.899, 3.6, 0.658, 11.282, 1.39, 8.669, 2.0),
    2: (12.76, 3.717, 5.508, 6.433, 3.22, 3.859, 4.98),
    3: (33.696, 3.939, 11.14048, 0.8, 6.948, 2.0, 3.111),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -4.56e-05, -2.26e-07, 1.56e-10, -7.25e-11),
    6: (0.0, -2.85e-05, -1.53e-07, -2.4e-10, -6.69e-11),
    15: (0.0, 2.49e-04, 5.48e-06, 6.95e-10, 2.83e-09),
    16: (0.0, 2.47e-04, 4.8e-06, -1.18e-07, 1.24e-09),
    23: (0.0, -1.3e-04, -1.62e-06, -5.11e-07, 9.25e-09),
    24: (0.0, 3.74e-04, 1.65e-05, -1.96e-06, 4.59e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d24):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (43.628, 0.8, (1.9229, 20.884)),  # 1
        (14.163, 2.06, None),
        (INF, 11.74, (1.8467, 23.785)),
        (INF, 0.345, None),
        (25.297, 2.251, (1.7433, 49.326)),  # 5
        (-140.649, 0.1, None),
        (19.783, 3.0, (1.497, 81.608)),
        (-31.752, d8, None),
        (-43.377, 0.5, (1.883, 40.805)),
        (7.611, 1.248, None),  # 10
        (-17.123, 0.54, (1.7725, 49.624)),
        (7.642, 1.428, (1.9229, 20.884)),
        (146.839, d13, None),
        (INF, 0.6, None),  # 14: stop
        (9.316, 2.611, (1.7308, 40.5)),  # 15
        (-52.424, 0.75, None),
        (9.726, 3.65, (1.6477, 33.841)),
        (-5.076, 0.55, (1.9229, 20.884)),
        (116.814, d19, None),
        (-22.586, 0.64, (1.8061, 33.269)),  # 20
        (8.465, 1.638, (1.497, 81.608)),
        (-7194.674, d22, None),
        (7.937, 2.6, (1.5831, 59.461)),
        (27.627, d24, None),
        (INF, 1.7, (1.5168, 64.198)),  # 25
        (INF, 1.12, None),
        (INF, 0.5, (1.5168, 64.198)),
        (INF, 0.99, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7505210B2/embodiment-3")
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
