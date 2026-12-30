"""Wide angle projection television lens, 59.9 mm F/1.16, table VIII. Optiland 0.7.1.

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
    1: (0.0, -6.61e-07, 6.142e-10, -6.622e-14, -1.393e-17, -2.43e-21, 1.563e-24),
    2: (0.01, -2.06e-07, 4.789e-10, 7.782e-13, -3.658e-17, -2.609e-19, 1.876e-22),
    3: (-0.1, -3.027e-06, -1.45e-09, 9.528e-13, 9.204e-16, 3.834e-19, -6.338e-22),
    4: (-0.1, -1.253e-06, -1.931e-10, 1.797e-13, 9.855e-16, 2.385e-19, -4.361e-22),
    7: (0.01, 1.513e-06, 1.125e-09, 4.918e-14, 1.133e-16, 3.723e-19, -1.457e-22),
    8: (0.0, 1.17e-06, 3.626e-10, 5.665e-13, 1.747e-16, 5.614e-20, -2.52e-22),
    9: (-1.0, -9.168e-06, 7.186e-09, -2.363e-11, 1.905e-14, 2.074e-18, -9.613e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (127.931, 6.3, 1.491),  # 1
    (57.092, 34.09, None),
    (222.5, 7.6, 1.491),
    (-106.51, 18.447, None),
    (475.181, 19.797, 1.517),  # 5
    (-61.926, 0.26, None),
    (104.647, 11.0, 1.491),
    (-922.486, 39.155, None),
    (-49.326, 2.0, 1.491),
    (INF, 9.599921, None),  # 10
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4801196A/table-viii")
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
