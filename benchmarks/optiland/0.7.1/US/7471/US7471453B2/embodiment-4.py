"""US7471453B2/embodiment-4: zoom lens, 9 elements, 5.83 to 23.19 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d12, d18, d20, d22; F/4 is assumed, no result depends on it
    1: (5.83, 4.0, 0.8, 23.001, 4.47, 3.139, 1.086626),
    2: (11.6, 4.0, 10.802, 10.791, 6.016, 3.795, 1.082559),
    3: (23.19, 4.0, 16.304, 0.3, 10.702, 4.109, 1.094786),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -2.36e-04, 9.1e-06, -1.16e-07, 3.13e-10),
    10: (0.0, -2.45e-04, 9.51e-06, -1.11e-07, 1.95e-11),
    16: (0.0, -3.68e-04, -7.08e-06, -8.59e-07, 3.71e-08),
    19: (0.0, -7.4e-05, 1.7e-06, -6.65e-08, 1.54e-09),
}  # fmt: skip


def rows(d6, d12, d18, d20, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (31.796, 1.0, (1.84666, 23.8)),  # 1
        (22.088, 6.895, None),
        (INF, 19.0, (1.84666, 23.8)),
        (INF, 0.3, None),
        (23.158, 3.891, (1.72916, 54.7)),  # 5
        (286.387, d6, None),
        (21.533, 1.0, (1.8061, 33.3)),
        (8.481, 4.626, None),
        (-24.301, 0.8, (1.66547, 55.2)),
        (14.139, 0.792, None),  # 10
        (16.605, 2.3, (1.84666, 23.8)),
        (-188.578, d12, None),  # 12: stop
        (INF, 1.9, None),
        (8.227, 1.8, (1.72916, 54.7)),
        (596.126, 1.619, None),  # 15
        (8.336, 1.9, (1.66547, 55.2)),
        (-89.535, 0.7, (1.84666, 23.8)),
        (5.717, d18, None),
        (10.386, 2.15, (1.8047, 41)),
        (20.893, d20, None),  # 20
        (INF, 2.1, (1.5168, 64.2)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7471453B2/embodiment-4")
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
