"""Projection lens, 14 elements, 10.1 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 0.51  # no value depends on it
DISTANCE = 1100.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.3644e-05, -1.0494e-08, 7.2586e-12, -2.0652e-15),
    2: (0.0, 1.0026e-05, -2.3509e-09, -1.2569e-11, 6.7618e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (281.953, 5.5, 1.525),  # 1
    (51.339, 9.3, None),
    (45.011, 2.6, 1.67),
    (16.6, 12.5, None),
    (-63.658, 2.1, 1.743),  # 5
    (22.831, 15.2, None),
    (41.789, 11.2, 1.673),
    (-22.798, 2.0, 1.847),
    (-41.292, 13.0, None),
    (64.543, 1.8, 1.773),  # 10
    (12.224, 7.5, 1.62),
    (-138.546, 3.0, None),
    (-24.632, 1.7, 1.847),
    (-72.509, 0.4, None),
    (20.672, 5.8, 1.62),  # 15
    (-20.672, 1.8, 1.834),
    (24.825, 4.9, 1.516),
    (-24.825, 0.3, None),
    (62.085, 1.7, 1.834),
    (15.18, 4.6, 1.487),  # 20
    (-57.341, 0.3, None),
    (52.393, 3.0, 1.487),
    (-52.393, 35.66, None),  # 23
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7184219B2/lens-table-1")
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
out["bf"] = focus(lens)
print(json.dumps(out))
