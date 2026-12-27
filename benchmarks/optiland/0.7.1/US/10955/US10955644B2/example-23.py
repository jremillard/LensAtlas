"""US10955644B2/example-23: zoom lens, 21 elements, 102 to 392.13 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d25, d28
    1: (102.0, 4.08, 12.94, 97.4, 4.27, 32.23),
    2: (199.99, 4.08, 51.47, 43.07, 9.32, 27.18),
    3: (392.13, 4.08, 85.77, 4.57, 2.99, 33.51),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -3.42868e-07, 5.46714e-09, -1.74774e-12),
    24: (0.0, -1.15038e-05, 1.97573e-09, -2.10793e-12),
}  # fmt: skip


def rows(d5, d10, d25, d28):
    """Surfaces 1 to 36: radius, thickness, (index, Abbe number)."""
    return [
        (148.261, 16.65, (1.43875, 94.66)),  # 1
        (-1019.961, 0.2, None),
        (113.409, 3.63, (1.834, 37.16)),
        (74.43, 14.24, (1.43875, 94.66)),
        (675.743, d5, None),  # 5
        (478.085, 2.36, (1.497, 81.54)),
        (35.527, 7.16, (1.85478, 24.8)),
        (45.697, 11.42, None),
        (-77.183, 1.8, (1.72916, 54.68)),
        (854.382, d10, None),  # 10
        (53.398, 10.0, (1.70154, 41.24)),
        (-1854.279, 1.51, None),
        (35.452, 6.81, (1.497, 81.54)),
        (479.58, 2.51, None),
        (INF, 2.02, None),  # 15: stop
        (-374.63, 3.42, (2.001, 29.13)),
        (26.523, 8.0, (1.497, 81.54)),
        (-106.871, 4.66, None),
        (-190.014, 3.67, (1.801, 34.97)),
        (-26.724, 1.25, (1.72916, 54.68)),  # 20
        (322.259, 1.1, None),
        (-126.125, 1.15, (1.788, 47.37)),
        (82.894, 3.5, None),
        (31.074, 9.02, (1.61881, 63.85)),
        (-48.918, d25, None),  # 25
        (120.921, 1.13, (1.6968, 55.53)),
        (20.985, 2.02, (1.8081, 22.76)),
        (26.393, d28, None),
        (59.215, 2.0, (1.72825, 28.46)),
        (-56.117, 1.0, (1.7725, 49.6)),  # 30
        (27.371, 7.95, None),
        (39.512, 4.5, (1.8081, 22.76)),
        (-43.396, 0.2, None),
        (-78.699, 3.6, (1.85478, 24.8)),
        (-23.509, 1.5, (1.94595, 17.98)),  # 35
        (75.661, 29.27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10955644B2/example-23")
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
