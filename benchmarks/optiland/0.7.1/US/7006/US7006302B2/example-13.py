"""US7006302B2/example-13: zoom lens, 7 elements, 7.949 to 23.849 mm, f/3.31 to 4.45. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (7.949, 3.31, 30.32, 19.52, 3.22, 3.83),
    2: (15.0, 3.59, 16.59, 6.94, 9.33, 4.0),
    3: (23.849, 4.45, 10.5, 2.2, 18.17, 2.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-13.992, -3.65766e-05, 2.62458e-07, 3.33132e-08, 2.43049e-09),
    4: (3089.485, -1.96439e-04, -2.86122e-06, 1.6372e-07, 5.06912e-10),
    6: (-0.131, 3.45366e-05, -3.02117e-06, 0.0, 0.0),
    7: (0.0, 1.96643e-04, -2.38883e-06, -3.81744e-08, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (72.196, 1.2, (1.72647, 54.94)),  # 1
        (7.9, 3.23, None),
        (32.21, 2.4, (1.847, 24)),
        (345.667, d4, None),
        (INF, 0.8, None),  # 5: stop
        (9.306, 2.0, (1.77902, 48.33)),
        (207.814, 0.1, None),
        (15.087, 2.4, (1.79437, 42.61)),
        (-9.822, 2.91, (1.72737, 28.16)),
        (4.71, 1.3, None),  # 10
        (8.637, 1.5, (1.7988, 39.86)),
        (12.918, d12, None),
        (41.673, 2.0, (1.80825, 35.09)),
        (-64.206, d14, None),
        (INF, 0.96, (1.54771, 62.84)),  # 15
        (INF, 0.6, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7006302B2/example-13")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
