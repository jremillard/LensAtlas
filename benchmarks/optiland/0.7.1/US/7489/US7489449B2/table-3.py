"""US7489449B2/table-3: zoom lens, 11 elements, 16.75 to 26.72 mm, f/2.2 to 2.85. Optiland 0.7.1.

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
    1: (16.75, 2.2, 21.14, 20.53, 1.03, 33.5, 0.53043),
    2: (21.17, 2.5, 10.85, 21.57, 2.08, 38.86, 0.432328),
    3: (26.72, 2.85, 3.49, 20.31, 3.62, 44.8, 0.290202),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    15: (-1.0, -7.9591626e-05, -3.951549e-05, -3.4244703e-06, -9.4250262e-08, 6.1440593e-09, 1.0645256e-09, 1.1050783e-10, 9.7472559e-12, 5.0631064e-13, -5.4447386e-14, -2.0833345e-14, -3.3494952e-15, -2.3822591e-16, -2.8085182e-17, 1.0107697e-17, 2.0826063e-21, 2.4986267e-37, 3.9921875e-38),
    16: (-1.0, -3.9701683e-05, 8.4130783e-07, -2.6608757e-06, 2.1560723e-08, 1.3872093e-08, 1.0766851e-09, -2.5105616e-11, -1.7479264e-11, -2.5756205e-12, -1.7364162e-13, 1.4328772e-14, 6.500551e-15, 7.8565064e-16, -1.1350333e-16, -1.1529447e-18, -8.7157272e-33, -7.3608398e-38, -1.0839844e-38),
}  # fmt: skip


def rows(d10, d12, d14, d22, d24):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (55.736, 6.03, (1.5168, 64.2)),  # 1: stop
        (295.794, 0.5, None),
        (36.714, 1.61, (1.7725, 49.6)),
        (20.487, 5.48, None),
        (96.694, 1.4, (1.834, 37.2)),  # 5
        (23.019, 4.28, None),
        (685.397, 3.68, (1.84666, 23.8)),
        (-47.457, 0.2, None),
        (-43.752, 1.3, (1.56384, 60.7)),
        (41.087, d10, None),  # 10
        (43.375, 3.69, (1.60342, 38)),
        (-196.323, d12, None),
        (22.937, 4.25, (1.61272, 58.7)),
        (-61.417, d14, None),
        (74.827, 1.5, (1.68893, 31.1)),  # 15
        (18.18, 3.09, None),
        (-21.254, 1.2, (1.80518, 25.4)),
        (100.782, 0.15, None),
        (170.615, 3.49, (1.58913, 61.2)),
        (-25.579, 0.2, None),  # 20
        (112.014, 5.06, (1.62004, 36.3)),
        (-21.468, d22, None),
        (INF, 3.0, (1.48749, 70.2)),
        (INF, d24, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7489449B2/table-3")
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
