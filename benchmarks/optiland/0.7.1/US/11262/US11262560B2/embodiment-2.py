"""Infrared lens with four plastic lenses, 4 elements, 1.91 mm, f/1.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 0.096  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    3: (-1.3375, -0.057726, -0.11778, 0.38161, -0.61462, 0.30483, -0.12136, 0.078681),
    4: (-0.87976, -0.22561, -0.04113, 0.33449, -0.64893, 0.36999, -0.12328, 0.17845),
    5: (-0.14908, -0.13155, -0.0088587, 0.19932, -0.89135, 1.2219, -0.65868, 0.14616),
    6: (2.6578, -0.049772, 0.30901, -1.3069, 1.8932, -1.7672, 0.9456, -0.17226),
    7: (-223.72, -0.033211, 1.2416, -6.1987, 15.129, -20.61, 14.817, -4.3777),
    8: (-0.34023, 0.62264, -1.5636, 2.7883, -2.603, 1.3647, -0.37415, 0.12925),
    9: (-1.8153, -0.37003, -0.12926, 0.16627, 0.23069, -0.56464, 0.38511, -0.081487),
    10: (-4.1091, -0.088486, -0.36141, 0.74053, -0.78884, 0.4546, -0.13056, 0.013152),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.179, None),  # 1
    (INF, -0.179, None),
    (1.167, 0.285, 1.6174),
    (1.042, 0.158, None),
    (1.416, 0.541, 1.6174),  # 5
    (4.742, 0.273, None),
    (-3.952, 0.39, 1.6174),
    (-1.118, 0.034, None),
    (1.199, 0.298, 1.6174),
    (0.855, 0.424, None),  # 10
    (INF, 0.3, 1.51),
    (INF, 0.3, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US11262560B2/embodiment-2")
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
