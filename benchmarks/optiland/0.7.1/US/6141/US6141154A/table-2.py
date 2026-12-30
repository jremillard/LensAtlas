"""Color corrected projection lens for flight simulators, 132 mm, F/1.13, table 2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d20
    1: (3603.7, 22.0, 3.52),
    2: (4120.6, 20.4, 2.94),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 9.6035e-08, -5.4951e-12, 1.73e-16, 4.2606e-21, -1.9314e-24, 7.5004e-29),
    2: (4.0, 8.9656e-08, 5.5927e-13, -2.4936e-16, 4.5669e-20, 4.1155e-24, -5.9595e-28),
    5: (-25.0, -2.2151e-08, -3.6015e-12, 8.1074e-16, 6.5546e-20, -6.6674e-24, 3.4103e-30),
    6: (0.0, 1.4294e-08, 1.3153e-12, 4.75e-16, 5.7685e-21, -1.1578e-25, -2.1265e-28),
    17: (0.0, 1.0488e-08, -1.0919e-11, -2.5443e-16, -3.517e-21, 1.4947e-24, 7.7832e-29),
    18: (-12.0, 1.6872e-08, -8.6191e-12, -6.0153e-16, 1.5494e-20, 4.4859e-24, -1.7395e-28),
    19: (0.0, 9.1806e-08, 8.9085e-12, -7.4104e-15, 1.5734e-18, -8.9131e-23, -3.3942e-29),
}  # fmt: skip


def rows(d9, d20):
    """Surfaces 1 to 24: radius, thickness, index."""
    return [
        (23000.0007, 16.0, 1.49354),  # 1
        (244.4418, 43.0, None),
        (-489.7119, 14.0, 1.48914),
        (489.7119, 8.9, None),
        (341.6551, 16.0, 1.49354),  # 5
        (460.3655, 62.55, None),
        (INF, 1.7, None),
        (1215.308, 32.0, 1.64129),
        (-225.2786, d9, None),
        (232.9944, 42.0, 1.64129),  # 10
        (-571.8435, 0.48, None),
        (347.0329, 32.8, 1.59142),
        (-429.4207, 0.04, None),
        (-428.157, 11.0, 1.81272),
        (163.6727, 48.0, 1.51872),  # 15
        (-314.1584, 7.0, None),
        (-468.2473, 17.0, 1.49354),
        (-322.76, 79.09586, None),
        (-101.3095, 5.0, 1.49354),
        (-2731.248, d20, None),  # 20
        (INF, 7.0, 1.57487),
        (INF, 4.3, 1.42),
        (INF, 7.0, 1.539),
        (INF, 0.0, None),  # 24
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6141154A/table-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_1"] = magnification(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
