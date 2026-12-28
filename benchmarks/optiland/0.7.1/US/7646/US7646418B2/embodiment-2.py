"""US7646418B2/embodiment-2: zoom lens, 14 elements, 17.02 to 63.42 mm, f/3.6 to 5.23. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d13, d18, d21, d24
    1: (17.02, 3.6, 1.0, 20.035, 20.771, 1.7),
    2: (34.04, 4.05, 12.128, 8.907, 11.435, 11.036),
    3: (63.42, 5.23, 20.235, 0.8, 5.402, 17.069),
}

ASPHERES = {  # surface: K, A4, A6, A8
    19: (0.0, -6.7074e-06, -2.7247e-09, 1.9894e-11),
    22: (0.0, -5.103e-06, 1.0135e-08, -4.1407e-11),
}  # fmt: skip


def rows(d13, d18, d21, d24):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (178.908, 3.09, (1.51742, 52.2)),  # 1
        (INF, 0.2, None),
        (66.286, 1.5, (1.8042, 46.5)),
        (24.894, 5.573, None),
        (87.956, 1.5, (1.8042, 46.5)),  # 5
        (32.071, 5.551, None),
        (INF, 28.094, (1.834, 37.3)),
        (INF, 1.0, None),
        (62.786, 3.881, (1.7552, 27.5)),
        (-89.544, 0.2, None),  # 10
        (39.747, 1.0, (1.92286, 20.9)),
        (21.225, 5.379, (1.62041, 60.3)),
        (-82.747, d13, None),
        (INF, 1.0, (1.883, 40.8)),
        (28.164, 3.06, None),  # 15
        (-34.4, 0.9, (1.883, 40.8)),
        (19.006, 2.645, (1.92286, 20.9)),
        (100.0, d18, None),
        (40.496, 2.926, (1.73077, 40.5)),
        (-88.722, 2.5, None),  # 20
        (INF, d21, None),  # 21: stop
        (74.106, 4.515, (1.6935, 53.2)),
        (-21.667, 1.0, (1.84666, 23.8)),
        (-40.381, d24, None),
        (-16337.01, 1.0, (1.90366, 31.3)),  # 25
        (20.0, 5.663, (1.58144, 40.9)),
        (-78.42, 1.019, None),
        (INF, 74.3, (1.65844, 50.9)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7646418B2/embodiment-2")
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
