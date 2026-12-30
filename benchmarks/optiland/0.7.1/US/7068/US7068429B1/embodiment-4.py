"""Zoom lens, 10 elements, 6.34 to 17.93 mm, f/3.59 to 4.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.32  # no value depends on it

POSITIONS = {  # d8, d13, d16, d21, d23
    1: (0.23, 6.79, 5.29, 9.8, 0.009219),
    2: (6.8, 0.21, 1.93, 13.16, 0.040953),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12
    7: (-0.0957614, 0.00024520549, -7.9692904e-05, -2.8018362e-05, 5.0025113e-06, 9.0331766e-08, 6.6795346e-08, -6.6889889e-09, -1.4118112e-09, -3.7172727e-10, -2.5741176e-11),
    8: (-0.0229428, 0.00044513947, -0.00018004757, 6.2236853e-06, 4.837846e-06, -6.415753e-08, 3.0444581e-08, -1.377677e-08, -2.5760713e-09, -1.0405539e-10, 7.5729919e-12),
    14: (0.132941, 0.0, 6.8550321e-05, 0.0, 3.8417326e-06, 0.0, 2.0596064e-06, 0.0, -1.0909457e-07, 0.0, 0.0),
    15: (-0.0012606, 0.0, 0.00036694963, 0.0, 2.7410339e-05, 0.0, -1.8018674e-06, 0.0, 9.3620748e-08, 0.0, 0.0),
    20: (0.7000254, 0.00024261209, 0.000537201, 8.8773062e-06, 3.0577261e-05, 2.3271041e-07, 2.6163662e-06, 3.5827687e-11, 7.2786675e-08, -5.1735533e-11, 1.6894719e-13),
    21: (0.0333767, -0.0001003536, 0.0027951369, -7.2485598e-05, 7.3517201e-05, -4.8998957e-07, 1.087563e-05, -1.0550646e-09, 1.8032897e-07, -1.7358934e-10, -2.5370451e-11),
}  # fmt: skip


def rows(d8, d13, d16, d21, d23):
    """Surfaces 1 to 23: radius, thickness, index."""
    return [
        (54.8917, 0.76, 1.92286),  # 1
        (10.9715, 2.09, None),
        (INF, 8.1, 1.83481),
        (INF, 0.05, None),
        (INF, 1.25, 1.7552),  # 5
        (-37.2448, 0.1, None),
        (14.0779, 2.35, 1.58809),
        (-19.1783, d8, None),
        (58.3809, 0.58, 1.72916),
        (8.3596, 1.09, None),  # 10
        (-9.2871, 0.6, 1.804),
        (12.968, 1.55, 1.92286),
        (-168.8569, d13, None),
        (8.6331, 1.25, 1.51007),
        (-76.064, 0.5, None),  # 15
        (INF, d16, None),
        (5.8907, 2.01, 1.83481),
        (-74.806, 0.59, 1.84666),
        (4.5889, 0.24, None),
        (5.6911, 1.6, 1.5153),  # 20
        (26.068, d21, None),
        (INF, 0.83, 1.5168),
        (INF, d23, None),  # 23
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7068429B1/embodiment-4")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
print(json.dumps(out))
