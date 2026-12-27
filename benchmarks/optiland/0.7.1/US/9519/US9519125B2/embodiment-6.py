"""US9519125B2/embodiment-6: zoom lens, 9 elements, 4.45 to 49.55 mm, f/3.22 to 6.58. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d3, d9, d14, d16
    1: (4.45, 3.22, 0.78, 14.31, 3.24, 3.97),
    2: (15.4, 5.27, 8.98, 5.74, 11.52, 3.26),
    3: (49.55, 6.58, 18.59, 0.5, 16.3, 2.31),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (16.12263, -1.64214e-03, 9.23698e-05, -2.64513e-06, 2.99956e-08),
    7: (1.45248, -2.14868e-03, 1.15364e-04, -4.62524e-06, 6.04166e-08),
    10: (-0.69228, -4.34105e-04, 1.81358e-05, -3.53997e-06, 0.0),
    11: (-8.45476, 8.77873e-05, 4.68967e-05, -1.21999e-05, 6.41493e-07),
    15: (-1.239, 1.07022e-03, -1.32833e-04, 6.74478e-06, -1.29292e-07),
    16: (-0.53066, 1.54529e-03, -1.75592e-04, 8.08269e-06, -1.43376e-07),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (17.86, 0.68, (2.001, 29.13)),  # 1: stop
        (11.841, 3.45, (1.6968, 55.46)),
        (219.99, d3, None),
        (-80.836, 0.5, (1.8061, 40.73)),
        (5.495, 1.9, None),  # 5
        (19.801, 0.7, (1.5312, 56.51)),
        (8.037, 0.1, None),
        (7.394, 1.51, (2.1042, 17.02)),
        (10.862, d9, None),
        (4.755, 1.37, (1.5892, 60.62)),  # 10
        (-13.623, 0.37, None),
        (7.08, 1.1, (1.8061, 33.27)),
        (49.174, 0.36, (1.8052, 25.46)),
        (3.418, d14, None),
        (32.056, 1.75, (1.5312, 56.51)),  # 15
        (-12.953, d16, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9519125B2/embodiment-6")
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
