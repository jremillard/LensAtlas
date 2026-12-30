"""Projection television lens, 83.85 mm, F/1.01. Optiland 0.7.1.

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
DISTANCE = 1044.755  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0957, -1.65e-06, -1.62e-09, 1.07e-12, -2.62e-16, 2.63e-20, -5.16e-25),
    2: (0.4893, -5.99e-07, -1.49e-09, 2.38e-12, -1.12e-15, 2.14e-19, -6.75e-24),
    3: (6.2517, 2.07e-06, 3.1e-10, 5.63e-13, -5.14e-16, 1.07e-19, -7.16e-25),
    4: (17.8616, 1.46e-06, -2.97e-10, 2.25e-13, -1.7e-16, 3.98e-20, 3.48e-25),
    7: (-64750000000000.0, -1.75e-06, 1.1e-09, -2.35e-12, 2.06e-15, -5.56e-19, -8.28e-24),
    8: (5.9063, 3.53e-07, 1.19e-10, 1.12e-12, -1.32e-15, 1.15e-18, -2.86e-22),
    9: (-0.1718, -6.39e-08, -1.25e-09, 2.25e-12, -1.42e-15, 4.29e-19, -6.11e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.631, 7.076, 1.4924),  # 1
    (128.327, 12.89, None),
    (-290.988, 10.0, 1.4924),
    (-228.167, 2.758, None),
    (71.333, 22.0, 1.59137),  # 5
    (-888.869, 18.419, None),
    (906.304, 10.0, 1.4924),
    (-110.0, 24.819, None),
    (-46.469, 5.5, 1.4924),
    (-11169.748, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-10")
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


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
print(json.dumps(out))
