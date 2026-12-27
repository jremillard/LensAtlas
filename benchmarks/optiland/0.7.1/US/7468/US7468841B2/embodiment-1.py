"""US7468841B2/embodiment-1: zoom lens, 8 elements, 5.5 to 15.4 mm, f/2.84 to 4.03. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d5, d11, d15
    1: (5.5, 2.84, 22.771, 1.914, 2.94),
    2: (7.72, 3.11, 13.469, 2.163, 5.066),
    3: (15.4, 4.03, 1.941, 3.348, 11.624),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.20866e-04, -2.49428e-06, 2.30481e-08, -2.3179e-10),
    10: (0.0, -1.05604e-04, -4.49991e-06, 1.72248e-07, -1.05206e-08),
    14: (0.0, -1.42896e-04, 3.23388e-07, -3.46717e-08, 8.34113e-10),
}  # fmt: skip


def rows(d5, d11, d15):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (27.812, 0.55, (1.8061, 40.7)),  # 1
        (7.738, 3.752, None),
        (241.733, 1.274, (1.7433, 49.2)),
        (10.925, 2.243, (1.80518, 25.5)),
        (54.912, d5, None),  # 5
        (18.364, 2.217, (1.72916, 54.7)),
        (-14.861, 0.45, (1.90366, 29.5)),
        (-36.692, 1.0, None),
        (INF, 1.716, None),  # 9: stop
        (6.41, 1.449, (1.58913, 61.3)),  # 10
        (20.266, d11, None),
        (11.379, 0.555, (1.80518, 25.5)),
        (4.729, 6.013, None),
        (8.829, 1.657, (1.48749, 70.4)),
        (-97.206, d15, None),  # 15
        (INF, 2.3, (1.5168, 64.2)),
        (INF, 0.7, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7468841B2/embodiment-1")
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
