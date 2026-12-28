"""US8358470B2/embodiment-2: zoom lens, 23 elements, 4.47 to 89.44 mm, f/1.45 to 1.46. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24

POSITIONS = {  # focal length, F-number, half field, d11, d20, d23
    1: (4.47, 1.45, 33.86, 0.85, 55.23, 4.28),
    2: (8.94, 1.45, 18.54, 22.26, 30.79, 7.31),
    3: (18.16, 1.45, 9.38, 36.83, 13.88, 9.65),
    4: (59.63, 1.45, 2.88, 50.73, 3.5, 6.13),
    5: (89.44, 1.46, 1.92, 53.23, 5.98, 1.16),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    12: (8.5886, -4.50041e-07, 7.05382e-06, 1.66019e-08, -1.80303e-08, -8.87373e-10, 7.49637e-11, 1.9934e-11, -8.01854e-13, -1.17115e-13, 5.80206e-15),
}  # fmt: skip


def rows(d11, d20, d23):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (-248.45, 2.3, (1.7495, 35.3)),  # 1
        (209.479, 5.49, None),
        (391.268, 2.3, (1.80518, 25.4)),
        (121.284, 13.79, (1.603, 65.4)),
        (-162.815, 7.48, None),  # 5
        (127.51, 7.34, (1.43875, 94.9)),
        (-55946.739, 0.15, None),
        (106.101, 6.89, (1.618, 63.3)),
        (865.964, 0.15, None),
        (69.05, 5.83, (1.72916, 54.7)),  # 10
        (158.452, d11, None),
        (228.519, 0.7, (1.883, 40.8)),
        (16.094, 5.93, None),
        (-123.223, 6.59, (1.80518, 25.4)),
        (-15.129, 0.7, (1.755, 52.3)),  # 15
        (30.692, 0.68, None),
        (23.413, 5.61, (1.60342, 38)),
        (-39.635, 0.88, None),
        (-24.853, 0.7, (1.83481, 42.7)),
        (-134.691, d20, None),  # 20
        (-28.312, 0.7, (1.7432, 49.3)),
        (46.74, 2.8, (1.84666, 23.8)),
        (-2634.956, d23, None),
        (INF, 1.3, None),  # 24: stop
        (360.024, 4.38, (1.65844, 50.9)),  # 25
        (-34.891, 0.15, None),
        (93.089, 2.2, (1.48749, 70.2)),
        (-3728.151, 0.15, None),
        (89.504, 6.0, (1.48749, 70.2)),
        (-32.08, 1.8, (1.7725, 49.6)),  # 30
        (-210.91, 29.53, None),
        (-28.796, 3.0, (1.80518, 25.4)),
        (-54.12, 0.7, None),
        (-55.093, 7.25, (1.57099, 50.8)),
        (-14.735, 3.64, (1.883, 40.8)),  # 35
        (-26.882, 0.3, None),
        (63.443, 6.89, (1.497, 81.5)),
        (-32.564, 2.0, None),
        (26.516, 3.69, (1.497, 81.5)),
        (INF, 2.35, None),  # 40
        (-54.286, 2.09, (1.80518, 25.4)),
        (-132.538, 5.0, None),
        (INF, 21.0, (1.70154, 41.2)),
        (INF, 6.75, (1.5168, 64.2)),
        (INF, 4.71, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8358470B2/embodiment-2")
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
