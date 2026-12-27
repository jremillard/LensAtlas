"""US10955644B2/example-18: zoom lens, 28 elements, 97.89 to 252.67 mm, f/2.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d11, d19, d22, d24
    1: (97.89, 2.91, 46.28, 55.11, 6.77, 14.38, 4.18),
    2: (157.48, 2.91, 73.12, 28.27, 7.51, 11.58, 6.24),
    3: (252.67, 2.91, 98.52, 2.87, 3.61, 14.85, 6.86),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.29861e-06, -3.96906e-09, 1.22868e-11, -4.18684e-14),
    14: (0.0, 3.84772e-06, -2.42464e-09, 1.17099e-11, -3.81267e-14),
    20: (-1.01, -1.65301e-09, 4.65449e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d22, d24):
    """Surfaces 1 to 47: radius, thickness, (index, Abbe number)."""
    return [
        (136.167, 12.48, (1.48749, 70.23)),  # 1
        (4007.094, 0.2, None),
        (126.381, 3.0, (1.673, 38.15)),
        (70.832, 17.39, (1.43875, 94.66)),
        (627.438, d5, None),  # 5
        (-1128.152, 3.17, (1.84666, 23.78)),
        (-89.953, 1.6, (1.48749, 70.23)),
        (49.32, 2.85, (1.8061, 33.27)),
        (61.759, 4.93, None),
        (-82.912, 1.5, (1.83481, 42.71)),  # 10
        (155.228, d11, None),
        (INF, 1.8, None),  # 12: stop
        (59.929, 5.95, (1.497, 81.54)),
        (-150.255, 1.98, None),
        (-683.173, 1.5, (1.84666, 23.78)),  # 15
        (83.039, 9.43, (1.59282, 68.63)),
        (-106.121, 0.2, None),
        (66.462, 7.65, (1.497, 81.54)),
        (-53.205, d19, None),
        (982.456, 1.5, (1.7432, 49.29)),  # 20
        (22.498, 2.9, (1.80518, 25.42)),
        (33.932, d22, None),
        (132.876, 1.4, (1.6968, 55.53)),
        (45.457, d24, None),
        (353.096, 3.02, (1.43875, 94.66)),  # 25
        (-47.475, 0.97, None),
        (119.943, 2.45, (1.85478, 24.8)),
        (-95.645, 0.9, (1.59282, 68.63)),
        (49.369, 1.86, None),
        (-178.717, 0.9, (1.7725, 49.6)),  # 30
        (54.524, 2.69, None),
        (43.898, 3.18, (1.6968, 55.53)),
        (-835.837, 3.49, None),
        (-51.576, 2.5, (2.001, 29.13)),
        (52.652, 8.32, (1.92286, 20.88)),  # 35
        (-45.826, 0.3, None),
        (-61.19, 2.0, (1.92286, 20.88)),
        (-153.015, 5.51, (1.883, 40.76)),
        (-69.884, 0.3, None),
        (90.469, 2.14, (1.883, 40.76)),  # 40
        (166.55, 0.3, None),
        (46.887, 9.41, (1.883, 40.76)),
        (-51.67, 1.5, (1.85478, 24.8)),
        (40.513, 3.61, None),
        (33.81, 4.69, (1.673, 38.15)),  # 45
        (919.956, 1.3, (1.92286, 20.88)),
        (48.339, 30.03, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-18")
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
