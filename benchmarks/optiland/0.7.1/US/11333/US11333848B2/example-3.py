"""Miniature camera lens, 4 elements, 3.66 mm, f/2.28. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.13183, -0.0068784, 0.020984, -0.013934, -0.082697, 0.12532, -0.10531),
    3: (69.284, -0.054701, -0.0047689, -1.0005, 2.0412, -1.5702, 0.41899),
    4: (3.8301, 0.086918, -0.019716, -0.69246, 1.3814, -0.93582, 0.24629),
    5: (31.749, 0.1676, 0.11491, -0.49514, 1.5185, -2.1021, 1.2432),
    6: (5.6798, -0.0091845, -0.072747, 0.14884, -0.019012, -0.10127, 0.08911),
    7: (-0.4824, -0.014664, 0.00021193, 0.025759, -0.028786, 0.024999, -0.0069408),
    8: (-182.87, -0.34703, 0.20424, -0.066356, 0.013514, -0.0015658, 7.7596e-05),
    9: (-8.6282, -0.1465, 0.072803, -0.024788, 0.0052321, -0.00063479, 3.337e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.22, None),  # 1
    (1.386, 0.743, 1.54),
    (12.616, 0.043, None),
    (-10.93, 0.236, 1.66),
    (16.228, 0.454, None),  # 5
    (-2.448, 0.877, 1.54),
    (-1.485, 0.643, None),
    (4.086, 0.355, 1.54),
    (1.172, 0.343, None),
    (INF, 0.21, 1.52),  # 10
    (INF, 0.4, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11333848B2/example-3")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
