"""US8320052B2/example-2: zoom lens, 12 elements, 14.27 to 41.05 mm, f/3.57 to 6.32. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d18, d21
    1: (14.27, 3.57, 29.73, 2.43, 4.25),
    2: (24.11, 4.66, 15.0, 2.08, 19.32),
    3: (41.05, 6.32, 1.01, 14.75, 20.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-0.615, 5.56263e-06, -2.88935e-07, 4.47855e-09, -2.99501e-11, 7.07912e-14),
    10: (-0.217, 3.97596e-05, 1.29567e-07, 5.98105e-09, -2.30087e-11, 0.0),
    17: (-2.6, -4.12586e-05, -4.64278e-08, -4.14309e-08, 2.95789e-10, 0.0),
    18: (9.152, 6.16742e-05, 6.03528e-07, -2.84514e-08, 2.7866e-10, 0.0),
    21: (0.0, 4.38655e-06, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d18, d21):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (122.544, 2.22, (1.7725, 49.6)),  # 1
        (20.999, 3.26, None),
        (87.781, 1.64, (1.58313, 59.38)),
        (14.775, 8.06, None),
        (27.761, 2.25, (1.84666, 23.78)),  # 5
        (54.71, d6, None),
        (55.298, 3.01, (1.883, 40.76)),
        (-72.263, 2.61, None),
        (INF, 1.88, None),  # 9: stop
        (13.045, 4.18, (1.497, 81.54)),  # 10
        (-36.446, 0.99, (1.91082, 35.25)),
        (25.454, 3.75, None),
        (73.133, 1.41, (1.5927, 35.31)),
        (16.254, 0.4, None),
        (11.468, 3.69, (1.51742, 52.43)),  # 15
        (16.935, 0.48, None),
        (16.209, 5.19, (1.497, 81.61)),
        (-98.578, d18, None),
        (721.35, 1.0, (1.834, 37.16)),
        (23.547, 0.8, (1.63387, 23.38)),  # 20
        (62.069, d21, None),
        (-91.27, 4.09, (1.7859, 44.2)),
        (-34.762, 10.0, None),
        (INF, 4.8, (1.51633, 64.14)),
        (INF, 1.5, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8320052B2/example-2")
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
