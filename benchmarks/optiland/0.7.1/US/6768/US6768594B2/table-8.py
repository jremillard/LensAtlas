"""Projection television lens, 87.31 mm, F/1.07. Optiland 0.7.1.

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
DISTANCE = 1050.896  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.5035, -1.56e-06, -1.61e-09, 1.07e-12, -2.62e-16, 2.61e-20, -5.01e-25),
    2: (2.3056, -5.5e-07, -1.51e-09, 2.35e-12, -1.13e-15, 2.12e-19, -6.42e-24),
    3: (2.5268, 2.09e-06, 2.93e-10, 5.53e-13, -5.18e-16, 1.06e-19, -6.58e-25),
    4: (18.0775, 1.42e-06, -2.66e-10, 2.38e-13, -1.68e-16, 3.92e-20, -7.18e-25),
    7: (-64750000000000.0, -1.63e-06, 1.27e-09, -2.26e-12, 2.07e-15, -5.84e-19, 6.91e-24),
    8: (7.2557, 2.13e-07, 1.27e-10, 1.09e-12, -1.31e-15, 1.17e-18, -2.87e-22),
    9: (0.1201, -4.88e-07, -9.34e-10, 1.96e-12, -1.57e-15, 4.93e-19, 1.64e-23),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (100.0, 10.0, 1.4924),  # 1
    (183.411, 10.69, None),
    (-247.993, 10.0, 1.4924),
    (-224.144, 2.785, None),
    (68.092, 22.0, 1.59137),  # 5
    (-606.684, 16.948, None),
    (12802.927, 10.0, 1.4924),
    (-140.134, 26.792, None),
    (-48.154, 5.513, 1.4924),
    (-173.882, 12.6, 1.44703),  # 10
    (INF, 14.1, 1.56232),
    (-350.0, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6768594B2/table-8")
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
