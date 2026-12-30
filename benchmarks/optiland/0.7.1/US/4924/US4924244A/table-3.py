"""Projection television lens with seven lenses, corrected for color, f = 94.63 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 1.0  # no value depends on it
DISTANCE = 1008.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-4.69768, 6.5614e-08, -1.3028e-09, 4.6592e-13, -5.617e-17),
    5: (0.435757, -1.3933e-06, -1.064e-09, 5.2906e-13, -9.1357e-17),
    10: (17.6203, 1.1842e-06, 1.1907e-09, 1.61449e-13, -3.2794e-16),
    11: (-11.6155, 8.5078e-07, 1.5334e-09, 3.9254e-13, -3.0965e-16),
    12: (-2.0021, -5.2545e-07, 5.9297e-10, -8.5108e-13, 3.5374e-16),
    15: (4.58135, 2.3355e-07, -1.1824e-10, 1.4486e-14, -5.5873e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (995.773, 3.0, 1.6242),  # 1
    (200.0, 13.0, 1.6229),
    (-953.211, 2.0, None),
    (72.188, 8.61517, 1.4934),
    (65.172, 26.237, None),  # 5
    (100.16, 28.0, 1.6229),
    (-65.0, 2.4, 1.7921),
    (-102.162, 8.0, None),
    (INF, 24.732, None),
    (-217.799, 8.55, 1.4934),  # 10
    (-104.931, 26.0, None),
    (-44.191, 3.67, 1.4934),
    (-70.0, 10.9, 1.4446),
    (INF, 13.4, 1.5399),
    (-341.28, 0.0, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4924244A/table-3")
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = None  # this program cannot calculate it
print(json.dumps(out))
