"""Camera lens, 8 elements, 10.324 mm, f/1.64. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 5
EPD = 0.52  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    6: (7.1097, -0.00074369, 1.5427e-05, -2.448e-06, -6.1634e-08, 6.1381e-09, 2.1801e-11, -6.4105e-12, -3.6243e-13, 4.1102e-16),
    7: (1.218, -0.00012876, -1.7511e-05, 9.1781e-07, -6.176e-08, -8.2329e-10, 2.0855e-11, 3.982e-12, 1.8157e-14, -1.4529e-14),
    12: (9.2365, 0.00049251, 4.6603e-06, 6.8843e-08, 4.9162e-10, -1.3981e-10, 4.3988e-12, 4.2025e-15, -1.814e-15, 4.5558e-17),
    13: (82.396, 0.00076077, 1.3807e-05, -1.1166e-07, 6.1183e-09, 6.6475e-11, -1.0447e-12, -1.3425e-13, 3.9939e-16, 1.704e-16),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -9.752, None),  # 1
    (15.235, 1.3, 1.5891),
    (6.09, 0.665, None),
    (6.872, 2.0, 1.7552),
    (6.631, 5.677, None),  # 5
    (14.259, 1.919, 1.6192),
    (-12.944, 0.2, None),
    (-43.18, 6.33, 1.497),
    (-6.956, 0.05, None),
    (-7.516, 0.25, 1.7618),  # 10
    (-29.156, 3.439, None),
    (20.835, 1.381, 1.8513),
    (599.901, 1.45, None),
    (10.933, 4.744, 1.734),
    (13.833, 2.271, None),  # 15
    (-10.674, 0.5, 1.8467),
    (-123.659, 0.2, None),
    (INF, 0.9, 1.5168),
    (INF, 0.2, None),  # 19
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US12724242B2/table-17")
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
