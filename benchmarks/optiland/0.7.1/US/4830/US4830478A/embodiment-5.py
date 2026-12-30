"""Projection television lens, 100 mm F/1.1, embodiment 5. Optiland 0.7.1.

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
DISTANCE = 1498.629  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -9.7142e-07, 1.1886e-10, -1.4065e-14, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, 4.9157e-07, -1.7179e-10, -6.6569e-15, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -8.858e-07, 3.0694e-09, -2.2827e-12, 9.0239e-16, 9.2987e-20, 3.054e-23, 4.3749e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-870.4, 17.99, 1.491),  # 1
    (-166.5, 16.8, None),
    (120.93, 15.76, 1.491),
    (-404.75, 12.18, None),
    (223.12, 5.15, 1.805),  # 5
    (75.57, 10.03, None),
    (79.17, 23.16, 1.62),
    (-115.68, 46.2, None),
    (-39.41, 3.48, 1.491),
    (INF, 9.9, None),  # 10
    (INF, 10.31, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-5")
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
