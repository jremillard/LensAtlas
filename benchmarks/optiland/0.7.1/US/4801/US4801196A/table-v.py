"""Wide angle projection television lens, 59.3 mm F/1.16, table V. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -4.387e-07, 3.231e-10, 1.228e-14, 2.045e-17, 3.842e-21, -2.393e-25),
    2: (0.01, -4.902e-07, -6.739e-10, 6.822e-13, -6.941e-17, -9.358e-21, 1.125e-22),
    3: (-0.1, 2.103e-06, 1.924e-10, 3.72e-14, 4.164e-18, -7.504e-20, -7.8e-23),
    4: (-0.1, 3.272e-06, 1.223e-09, 2.758e-13, -2.176e-16, -5.323e-20, -2.357e-22),
    5: (-1.0, 5.561e-07, 1.013e-11, 1.21e-13, -8.672e-17, 2.01e-21, 6.581e-24),
    6: (0.01, 1.745e-07, 4.263e-10, -8.047e-14, -8.637e-17, 1.253e-20, 7.957e-24),
    7: (0.01, -1.424e-06, -4.088e-10, 3.77e-14, 1.447e-17, -3.821e-21, -6.405e-24),
    8: (0.0, 1.481e-07, 8.845e-11, -3.592e-14, 9.401e-19, -1.344e-21, -4.806e-24),
    9: (-1.0, -1.133e-05, 1.062e-08, -2.544e-11, 1.775e-14, 8.784e-18, -1.615e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (167.615, 6.243, 1.491),  # 1
    (61.571, 8.017, None),
    (169.241, 6.0, 1.491),
    (313.028, 36.937, None),
    (47.382, 26.0, 1.491),  # 5
    (-258.912, 1.8, None),
    (219.059, 15.6, 1.491),
    (-66.734, 36.124, None),
    (-37.402, 2.0, 1.491),
    (INF, 9.354213, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4801196A/table-v")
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
