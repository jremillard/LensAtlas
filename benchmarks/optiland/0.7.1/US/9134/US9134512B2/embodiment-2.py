"""US9134512B2/embodiment-2: zoom lens, 19 elements, 18.69 to 270.83 mm, f/3.5 to 5.88. Optiland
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

POSITIONS = {  # focal length, F-number, d5, d13, d19, d22, d29, d32
    1: (18.69, 3.5, 0.35, 35.8, 2.03, 6.49, 0.97, 3.0),
    2: (60.72, 4.8, 31.36, 16.16, 5.53, 2.99, 3.16, 20.45),
    3: (270.83, 5.88, 62.38, 0.54, 7.29, 1.24, 3.55, 35.68),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 6.67557e-07, 2.58408e-09, -4.37755e-11, 1.05064e-13),
    16: (0.0, 1.0681e-05, 6.59227e-09, -5.28137e-11, 0.0),
    20: (0.0, 1.21078e-05, 1.92087e-08, -7.95974e-10, 6.32e-12),
    23: (0.0, -2.62525e-05, 2.74013e-08, 6.20287e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (115.594, 1.25, (1.7495, 35.3)),  # 1
        (58.382, 8.5, (1.497, 81.5)),
        (-543.881, 0.12, None),
        (56.65, 5.0, (1.497, 81.5)),
        (255.169, d5, None),  # 5
        (40.034, 1.25, (1.7725, 49.6)),
        (14.681, 7.87, None),
        (-36.261, 1.25, (1.816, 46.6)),
        (40.861, 0.15, None),
        (29.123, 4.5, (1.84666, 23.9)),  # 10
        (-53.894, 1.25, None),
        (-26.719, 1.25, (1.7725, 49.6)),
        (-703.034, d13, None),
        (INF, 0.75, None),  # 14: stop
        (24.464, 3.31, (1.64769, 33.8)),  # 15
        (-301.124, 0.1, None),
        (39.789, 1.0, (1.80518, 25.4)),
        (14.477, 5.28, (1.51633, 64.1)),
        (-41.259, d19, None),
        (-23.416, 2.3, (1.80518, 25.4)),  # 20
        (-16.046, 1.0, (1.64, 60.1)),
        (126.554, d22, None),
        (148.132, 3.5, (1.48749, 70.2)),
        (-21.599, 0.1, None),
        (-267.802, 4.2, (1.497, 81.5)),  # 25
        (-17.543, 1.25, (1.84666, 23.9)),
        (-113.528, 0.1, None),
        (77.73, 3.2, (1.85026, 32.3)),
        (-43.144, d29, None),
        (-584.224, 2.5, (1.80809, 22.8)),  # 30
        (-39.009, 1.0, (1.816, 46.6)),
        (29.031, d32, None),
        (-113.308, 2.0, (1.48749, 70.2)),
        (-48.95, 35.42, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9134512B2/embodiment-2")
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
