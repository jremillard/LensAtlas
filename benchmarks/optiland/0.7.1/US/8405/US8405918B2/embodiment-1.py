"""US8405918B2/embodiment-1: zoom lens, 6 elements, 5.15 to 19.36 mm, f/2.99 to 6.42. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (5.15, 2.99, 14.548, 4.094, 2.747),
    2: (9.78, 4.11, 5.797, 8.954, 2.51),
    3: (19.36, 6.42, 0.9, 18.329, 2.16),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, -6.1e-05, -1.1e-05, 4.207698e-07, -6.180496e-09),
    4: (-1.0, -3.35546e-04, -1.1e-05, 4.101066e-07, -9.272325e-09),
    9: (-1.0, -7.95692e-03, -7.76325e-04, 9.3e-05, -1e-05),
    10: (-1.0, -3.85866e-03, -3.58236e-04, 8.7e-05, -3e-06),
    11: (-1.0, 1.06443e-03, -1.60388e-04, 9e-06, -1.805444e-07),
    12: (-1.0, 2.03564e-03, -2.36486e-04, 1.3e-05, -2.477782e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-86.8225, 0.6, (1.618, 63.4)),  # 1
        (6.4588, 2.114, None),
        (12.7875, 1.52, (1.63219, 23)),
        (26.0, d4, None),
        (INF, -0.3, None),  # 5: stop
        (5.0186, 2.722, (1.88047, 40.1)),
        (-5.2745, 0.532, (1.76182, 26.6)),
        (5.708, 0.622, None),
        (8.6863, 0.9, (1.5247, 56.2)),
        (7.7379, d10, None),  # 10
        (20.4331, 1.6, (1.5247, 56.2)),
        (-12.9366, d12, None),
        (INF, 0.1, (1.45847, 67.8)),
        (INF, 0.0, None),
        (INF, 0.5, (1.56883, 56)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8405918B2/embodiment-1")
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
