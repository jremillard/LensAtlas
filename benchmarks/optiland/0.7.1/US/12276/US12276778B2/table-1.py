"""US12276778B2/table-1: zoom lens, 15 elements, 16.483 to 27.168 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d14, d16, d21, d23, d29
    1: (16.483, 2.91, 18.75, 1.811, 4.015, 2.001, 3.679, 13.855),
    2: (21.154, 2.91, 9.409, 3.62, 2.206, 2.699, 3.976, 17.311),
    3: (27.168, 2.91, 1.0, 4.826, 1.0, 3.872, 3.738, 21.54),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-3.51116, 3.95184e-05, -1.04764e-07, 2.03466e-10, 3.86021e-14, -8.90845e-16),
    4: (-0.254287, 4.4604e-06, -1.21409e-07, -2.84872e-10, 1.81562e-12, -6.56251e-15),
    20: (0.0, -1.85267e-05, -3.35761e-08, -5.84711e-10, -6.62524e-13, -6.09434e-15),
    21: (0.0, 1.96468e-05, -4.87985e-08, -1.40021e-09, 7.26759e-12, -4.33117e-14),
    28: (0.0, -1.82953e-04, 9.32881e-07, -7.67804e-09, 3.65908e-11, -1.24204e-13),
    29: (0.0, -1.40663e-04, 9.88945e-07, -5.42555e-09, 1.99451e-11, -3.31357e-14),
}  # fmt: skip


def rows(d8, d14, d16, d21, d23, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (75.315, 1.5, (1.8707, 40.73)),  # 1
        (18.685, 4.046, None),
        (28.684, 1.2, (1.6935, 53.2)),
        (15.681, 10.357, None),
        (-39.95, 0.8, (1.59282, 68.62)),  # 5
        (106.311, 0.2, None),
        (54.017, 5.621, (1.77047, 29.74)),
        (-60.895, d8, None),
        (31.304, 3.538, (1.73037, 32.23)),
        (-143.039, 7.158, None),  # 10
        (68.546, 3.181, (1.437, 95.1)),
        (-36.989, 0.8, (2.00069, 25.46)),
        (438.443, 1.095, None),
        (INF, d14, None),  # 14: stop
        (-30.169, 0.8, (1.91082, 35.25)),  # 15
        (-74.267, d16, None),
        (17.654, 1.0, (2.001, 29.13)),
        (12.807, 7.058, (1.497, 81.61)),
        (-41.211, 0.2, None),
        (28.448, 4.182, (1.59201, 67.02)),  # 20
        (-49.212, d21, None),
        (-125.116, 0.8, (1.91082, 35.25)),
        (27.205, d23, None),
        (43.396, 6.574, (1.92286, 20.88)),
        (-26.648, 0.2, None),  # 25
        (-48.78, 0.8, (2.00069, 25.46)),
        (55.282, 3.812, None),
        (-68.449, 1.251, (1.85135, 40.1)),
        (1315.39, d29, None),
        (INF, 2.5, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12276778B2/table-1")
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
