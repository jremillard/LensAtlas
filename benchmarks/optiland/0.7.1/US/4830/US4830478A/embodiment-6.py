"""Projection television lens, 100 mm F/1.1, embodiment 6. Optiland 0.7.1.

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
DISTANCE = 1510.647  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -3.9306e-07, -3.0059e-11, -2.7883e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 6.0497e-07, 2.865e-09, -2.5539e-12, 8.991e-16, 9.4519e-20, 3.111e-23, 4.46e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (104.81, 10.76, 1.491),  # 1
    (495.19, 8.37, None),
    (65.23, 13.84, 1.517),
    (131.62, 12.04, None),
    (121.18, 3.57, 1.805),  # 5
    (54.7, 14.45, None),
    (77.5, 23.69, 1.62),
    (-102.0, 42.3, None),
    (-39.81, 3.48, 1.491),
    (INF, 7.82, None),  # 10
    (INF, 10.3, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-6")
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
