"""Projection television lens with plastic aspheres, 11.79 mm F/3, embodiment 5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 11
EPD = 0.59  # no value depends on it
DISTANCE = 858.55  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (37.07323, 3.466149e-05, -8.559092e-08, 1.234039e-10, -6.162899e-14, -1.299142e-17, 2.139878e-20),
    2: (-4.342745, 3.812919e-05, -1.315087e-07, 2.409289e-10, -1.647443e-13, -1.138081e-18, 3.171298e-20),
    17: (-98.6391, 4.194747e-06, -1.523829e-07, -2.141446e-10, 2.682498e-12, -9.288939e-15, 1.209083e-17),
    18: (-5.714724, 6.472698e-06, -5.681415e-08, -5.013798e-10, 3.27029e-12, -8.951631e-15, 9.159071e-18),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-601.8854, 4.0, 1.491),  # 1
    (520.4573, 0.2703166, None),
    (40.02822, 2.1, 1.804),
    (22.41336, 10.15046, None),
    (498.9752, 5.784902, 1.712995),  # 5
    (32.25873, 14.10595, None),
    (264.9808, 16.99993, 1.816),
    (698.9414, 15.89897, None),
    (36.24176, 3.0, 1.80518),
    (543.6698, 8.3939, None),  # 10
    (INF, 15.38992, None),
    (-22.58841, 1.544061, 1.846658),
    (22.58841, 6.6, 1.804),
    (-59.80308, 1.892749, None),
    (41.59889, 8.0, 1.8042),  # 15
    (-43.25921, 0.4108565, None),
    (83.96508, 3.0, 1.491),
    (-180.2816, 5.05, None),
    (INF, 26.0, 1.5168),
    (INF, 3.0, None),  # 20
    (INF, 2.74, 1.471693),
    (INF, 1.562694, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6476981B1/embodiment-5")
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
print(json.dumps(out))
