"""Miniature camera lens, 4 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    1: (-10.2724816, -0.12738727, 1.8639758, -2.0491175, -6.3643957, 17.666027, -3.0776734, -37.425345, 31.097906),
    2: (-1.0, -0.079048807, 0.3548392, -5.028853, 18.689251, -38.20475, 28.385532, 16.427506, -25.175458),
    4: (-1.0, 0.057649121, -0.87865599, 4.9040501, -11.430925, 7.2320134, 38.045783, -90.152981, 62.365363),
    5: (-1.0, -0.015797904, -0.51352045, 2.0820733, -2.8434707, 8.4194806, -4.6913596, -16.371357, 17.503857),
    6: (-11.000009, -0.11422975, 0.44595608, -4.2940008, 14.41747, -15.04241, -7.2167769, 24.602204, -13.482195),
    7: (-4.9171073, -0.04536337, -0.044560949, 0.7435967, -2.4741448, 3.0220403, -0.16301019, -1.078105, 0.021930205),
    8: (0.0, 2.4416641, -12.557948, 27.065242, -32.291753, 22.328068, -12.357241, 6.7483387, -1.7751829),
    9: (-7.867877, 1.3744549, -5.4070313, 7.3919687, -4.2480912, -0.019600168, 0.75477518, 0.048460586, -0.11886476),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (1.018, 0.336, 1.536228),  # 1
    (5.965, 0.01, None),
    (INF, 0.08, None),
    (-2.188, 0.3, 1.639891),
    (-69.423, 0.08, None),  # 5
    (1.737, 0.45, 1.536228),
    (46.504, 0.974, None),
    (-1.26, 0.3, 1.536228),
    (5.888, 0.478, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8908082B2/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
