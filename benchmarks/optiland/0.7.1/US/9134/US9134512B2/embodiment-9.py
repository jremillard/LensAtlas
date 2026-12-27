"""US9134512B2/embodiment-9: zoom lens, 18 elements, 18.87 to 239.7 mm, f/3.15 to 5.71. Optiland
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
    1: (18.87, 3.15, 0.77, 31.31, 1.73, 11.8, 2.17, 37.71),
    2: (70.18, 4.68, 30.75, 8.85, 9.1, 4.43, 5.4, 56.94),
    3: (239.7, 5.71, 60.73, 0.32, 12.29, 1.24, 0.94, 69.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 2.19405e-06, 1.52063e-08, -1.33705e-10, 3.65346e-13),
    16: (0.0, 7.69558e-06, 1.39771e-08, -6.74331e-11, 0.0),
    20: (0.0, 2.95464e-06, 1.01796e-08, -1.83369e-10, 6.01235e-13),
    23: (0.0, -2.05239e-05, 1.51354e-08, -2.24418e-11, 0.0),
}  # fmt: skip


def rows(d5, d13, d19, d22, d29, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (88.225, 1.5, (1.801, 35)),  # 1
        (58.096, 8.6, (1.43875, 94.9)),
        (-250.533, 0.12, None),
        (57.401, 5.12, (1.43875, 94.9)),
        (187.731, d5, None),  # 5
        (89.048, 1.5, (1.854, 40.4)),
        (16.392, 6.0, None),
        (-41.056, 1.2, (1.883, 40.8)),
        (44.973, 0.15, None),
        (33.211, 4.83, (1.84666, 23.9)),  # 10
        (-33.154, 0.65, None),
        (-23.51, 1.1, (1.804, 46.6)),
        (-92.766, d13, None),
        (INF, 0.75, None),  # 14: stop
        (23.534, 2.85, (1.68893, 31.1)),  # 15
        (188.709, 0.1, None),
        (39.015, 1.0, (1.80518, 25.4)),
        (15.11, 5.89, (1.48749, 70.2)),
        (-66.433, d19, None),
        (-29.388, 3.88, (1.80518, 25.4)),  # 20
        (-16.392, 1.0, (1.6223, 53.2)),
        (58.889, d22, None),
        (53.929, 5.01, (1.48749, 70.2)),
        (-25.927, 0.1, None),
        (-394.712, 3.8, (1.43875, 94.9)),  # 25
        (-24.576, 1.25, (1.84666, 23.9)),
        (-119.423, 0.1, None),
        (50.435, 4.46, (1.741, 52.6)),
        (-58.015, d29, None),
        (120.618, 2.62, (1.80809, 22.8)),  # 30
        (-118.028, 1.0, (1.7725, 49.6)),
        (26.456, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9134512B2/embodiment-9")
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
