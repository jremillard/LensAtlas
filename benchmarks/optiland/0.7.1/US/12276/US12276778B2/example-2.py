"""US12276778B2/example-2: zoom lens, 16 elements, 15.451 to 29.1 mm, f/2.91 to 2.99. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16  # not given in the patent

POSITIONS = {  # focal length, F-number, d8, d15, d18, d23, d25, d31
    1: (15.451, 2.91, 24.106, 1.0, 4.362, 1.999, 2.907, 13.768),
    2: (21.205, 2.91, 11.497, 2.845, 2.517, 2.447, 3.442, 18.493),
    3: (29.1, 2.991, 1.0, 4.362, 1.0, 3.578, 3.445, 24.224),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.43315, 2.68966e-05, -7.00337e-08, 1.88812e-10, -1.21497e-13, -3.56905e-16),
    4: (-0.264495, 5.5514e-07, -1.00886e-07, -8.13545e-11, 1.00415e-12, -4.08886e-15),
    22: (0.0, -1.40215e-05, -6.45599e-09, -5.24081e-10, 3.26115e-12, -3.12121e-14),
    23: (0.0, 2.33066e-05, -1.95881e-08, -7.31914e-10, 4.91914e-12, -4.24454e-14),
    30: (0.0, -2.3563e-04, 1.08544e-06, -6.29397e-09, 3.34135e-11, -1.2087e-13),
    31: (0.0, -1.88067e-04, 1.23142e-06, -4.86586e-09, 1.72347e-11, -3.3519e-14),
}  # fmt: skip


def rows(d8, d15, d18, d23, d25, d31):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (67.684, 1.5, (1.8707, 40.73)),  # 1
        (19.242, 4.391, None),
        (28.804, 1.2, (1.6935, 53.2)),
        (16.289, 10.83, None),
        (-41.646, 0.8, (1.59282, 68.62)),  # 5
        (62.86, 0.2, None),
        (48.315, 6.598, (1.73037, 32.23)),
        (-54.14, d8, None),
        (30.419, 3.943, (1.7552, 27.53)),
        (-114.973, 3.588, None),  # 10
        (609.554, 2.672, (1.437, 95.1)),
        (-43.004, 0.8, (2.00069, 25.46)),
        (81.183, 0.2, None),
        (44.977, 2.524, (1.61997, 63.88)),
        (INF, d15, None),  # 15
        (INF, 3.189, None),  # 16: stop
        (-35.568, 0.8, (1.95375, 32.32)),
        (-140.627, d18, None),
        (17.431, 1.0, (2.00069, 25.46)),
        (12.938, 6.897, (1.497, 81.61)),  # 20
        (-55.17, 0.2, None),
        (26.343, 3.671, (1.61881, 63.85)),
        (-70.075, d23, None),
        (-144.89, 0.8, (1.91082, 35.25)),
        (25.92, d25, None),  # 25
        (37.682, 5.228, (1.92286, 20.88)),
        (-27.286, 0.2, None),
        (-52.223, 0.8, (2.00069, 25.46)),
        (45.679, 4.006, None),
        (-71.422, 1.344, (1.85135, 40.1)),  # 30
        (1030.011, d31, None),
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12276778B2/example-2")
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
