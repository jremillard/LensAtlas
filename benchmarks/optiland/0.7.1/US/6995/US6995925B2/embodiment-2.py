"""US6995925B2/embodiment-2: zoom lens, 5 elements, 5.18 to 14.4 mm, f/3.31 to 4.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d10
    1: (5.18, 3.31, 26.01, 0.0),
    2: (14.4, 4.73, 3.67, 9.52),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.33, 4.221e-05, -5.674e-07, 2.4e-09),
    2: (-1.29, 8.977e-04, 1.153e-06, 0.0),
    6: (0.2, -1.132e-04, -7.875e-07, -2.9e-08),
    7: (-3.9, 5.822e-04, 3.645e-06, 2.8e-08),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 12: radius, thickness, (index at the e line, Abbe number)."""
    return [
        (INF, 1.26, (1.51055, 56.3)),  # 1
        (4.514, 4.33, None),
        (9.199, 2.2, (1.7343, 28.3)),
        (13.48, d4, None),
        (INF, 1.08, None),  # 5: stop
        (6.714, 2.7, (1.51055, 56.3)),
        (-75.055, 1.54, None),
        (INF, 1.04, (1.83932, 37.1)),
        (5.8, 3.02, (1.48914, 70.4)),
        (-8.946, d10, None),  # 10
        (INF, 1.75, (1.51872, 64.2)),
        (INF, 12.45, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US6995925B2/embodiment-2")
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
            material=AbbeMaterialE(*glass) if glass else "air",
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
