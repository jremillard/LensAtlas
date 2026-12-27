"""US7489449B2/table-7: zoom lens, 11 elements, 16.75 to 26.71 mm, f/2.05 to 2.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d10, d12, d14, d22, d24
    1: (16.75, 2.05, 19.7, 21.82, 1.49, 33.5, 0.526565),
    2: (21.16, 2.34, 9.43, 22.84, 2.72, 39.1, 0.431834),
    3: (26.71, 2.7, 2.42, 21.16, 4.57, 45.03, 0.284534),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    15: (-1.0, -1.035344e-04, -4.4919518e-05, -3.5496227e-06, -1.0131108e-07, 3.9824904e-09, 7.22071e-10, 8.0720078e-11, 9.3347595e-12, 8.8358738e-13, 3.05021e-14, -8.4958313e-15, -2.0064778e-15, -1.8249307e-16, -2.6186592e-17, 5.1359e-18, 2.0826063e-21, 2.4986267e-37, 3.9921875e-38),
    16: (-1.0, -7.4030668e-05, 3.7547762e-06, -3.100427e-06, -3.2015221e-08, 1.1760558e-08, 1.352287e-09, 4.337232e-11, -9.1688212e-12, -1.9597767e-12, -1.6791332e-13, 7.8446395e-15, 5.306561e-15, 3.725391e-16, -1.0032141e-16, 2.7317807e-18, -8.7157272e-33, -7.3577881e-38, -1.0839844e-38),
}  # fmt: skip


def rows(d10, d12, d14, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (58.624, 5.11, (1.72916, 54.7)),  # 1: stop
        (177.513, 0.5, None),
        (39.339, 1.62, (1.83481, 42.7)),
        (20.648, 5.59, None),
        (106.016, 1.4, (1.834, 37.2)),  # 5
        (23.66, 3.99, None),
        (218.629, 3.88, (1.84666, 23.8)),
        (-51.399, 0.2, None),
        (-49.871, 1.3, (1.60311, 60.7)),
        (39.21, d10, None),  # 10
        (40.892, 3.79, (1.58144, 40.7)),
        (-210.669, d12, None),
        (24.06, 4.48, (1.60311, 60.7)),
        (-54.955, d14, None),
        (99.557, 1.5, (1.68893, 31.1)),  # 15
        (18.531, 3.3, None),
        (-23.519, 1.2, (1.80518, 25.4)),
        (-455.56, 0.15, None),
        (-634.448, 3.64, (1.5725, 57.8)),
        (-29.491, 0.2, None),  # 20
        (176.562, 4.96, (1.6134, 44.3)),
        (-20.847, d22, None),
        (INF, 3.0, (1.48749, 70.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489449B2/table-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
