"""US9507169B2/example-1: zoom lens, 16 elements, 18.38 to 102.92 mm, f/4.08 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d14, d22, d25, d29
    1: (18.38, 4.08, 1.0, 14.933, 2.762, 7.959, 12.514),
    2: (43.53, 5.35, 13.345, 5.901, 3.967, 6.754, 22.932),
    3: (102.92, 5.77, 26.894, 1.5, 1.995, 8.726, 33.258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -9.9255e-06, -5.5707e-08, 1.1972e-09, -4.1409e-12),
    19: (0.0, -7.1459e-06, -4.0032e-07, 2.1295e-08, -1.661e-10),
    20: (0.0, 3.1391e-05, -8.3685e-07, 3.2005e-08, -2.5109e-10),
    21: (0.0, -9.4262e-05, -9.418e-08, 5.847e-10, 1.5646e-10),
    22: (0.0, 4.0097e-05, 3.7533e-07, -1.1299e-08, 2.5018e-10),
}  # fmt: skip


def rows(d5, d14, d22, d25, d29):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (73.624, 1.5, (1.9229, 20.88)),  # 1
        (47.533, 4.392, (1.6968, 55.46)),
        (762.099, 0.2, None),
        (39.569, 3.581, (1.497, 81.61)),
        (189.703, d5, None),  # 5
        (75.508, 0.2, (1.5146, 49.96)),
        (75.209, 0.7, (1.883, 40.81)),
        (12.22, 4.142, None),
        (-31.855, 0.7, (1.8348, 42.72)),
        (23.848, 0.2, None),  # 10
        (18.883, 3.929, (1.8467, 23.78)),
        (-25.087, 1.112, None),
        (-16.264, 0.7, (1.883, 40.81)),
        (-52.982, d14, None),
        (INF, 1.0, None),  # 15: stop
        (12.902, 5.706, (1.4875, 70.44)),
        (-13.048, 0.7, (1.9108, 35.25)),
        (254.391, 0.5, None),
        (31.252, 2.135, (1.5533, 71.68)),
        (-63.334, 0.815, None),  # 20
        (42.506, 4.737, (1.592, 67.02)),
        (-15.482, d22, None),
        (54.729, 2.173, (1.8061, 33.27)),
        (-29.764, 0.7, (1.6968, 55.46)),
        (14.91, d25, None),  # 25
        (-13.675, 0.7, (1.9108, 35.25)),
        (-26.3, 0.358, None),
        (45.202, 1.95, (1.4875, 70.44)),
        (INF, d29, None),
        (INF, 2.0, (1.5168, 64.2)),  # 30
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9507169B2/example-1")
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
