"""US9753263B2/embodiment-2: zoom lens, 9 elements, 2.94 to 11.38 mm, f/1.26 to 3.11. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d8, d18
    1: (2.94, 1.26, 13.54, 10.6, 1.65),
    2: (11.38, 3.11, 3.15, 0.55, 11.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -3.07e-05, 1.11e-07, -4.82e-09, -1.53e-10),
    9: (-0.6403, -6.34e-05, -6.02e-07, 1.05e-09, -3.67e-10),
    10: (0.0, 7.01e-05, 9.64e-08, -1.61e-09, -8.88e-11),
    17: (-0.4246, -1.35e-04, -3.7e-05, -9.13e-07, -1.23e-07),
    18: (0.0, 1.63e-04, -2.88e-05, -7.71e-06, 2.12e-07),
}  # fmt: skip


def rows(d5, d8, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (17.489, 0.8, (2.001, 29.134)),  # 1
        (6.651, 6.28, None),
        (-17.055, 0.6, (1.5928, 68.6244)),
        (13.982, 2.34, (2.0017, 19.324)),
        (70.048, d5, None),  # 5
        (INF, 0.21, (1.518, 74.6)),
        (INF, 0.0, None),  # 7: stop
        (INF, d8, None),
        (8.091, 3.09, (1.5533, 71.6846)),
        (550.0, 0.15, None),  # 10
        (8.836, 3.52, (1.437, 95.1004)),
        (-25.468, 0.2, None),
        (47.86, 1.55, (2.1041, 17.018)),
        (-26.213, 0.6, (2.0006, 25.458)),
        (4.55, 2.68, (1.437, 95.1004)),  # 15
        (86.028, 0.15, None),
        (5.857, 2.08, (1.6889, 31.1605)),
        (9.006, d18, None),
        (INF, 1.3, (1.523, 58.5876)),
        (INF, 2.2, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9753263B2/embodiment-2")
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
