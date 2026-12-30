"""Projection television lens, 100 mm F/1.1, embodiment 8. Optiland 0.7.1.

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
DISTANCE = 2105.577  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -4.5029e-08, 1.1543e-10, 2.4821e-14, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.4954e-07, 1.6749e-10, 4.4094e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 1.0789e-06, 3.1363e-09, -2.5385e-12, 8.8236e-16, 9.4861e-20, 3.124e-23, 4.4883e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (74.2, 12.34, 1.491),  # 1
    (241.9, 18.49, None),
    (119.24, 11.41, 1.62),
    (2150.44, 10.68, None),
    (266.02, 4.82, 1.805),  # 5
    (60.52, 9.94, None),
    (72.35, 19.91, 1.62),
    (-103.88, 43.11, None),
    (-38.22, 3.43, 1.491),
    (INF, 3.96, None),  # 10
    (INF, 10.3, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-8")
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
