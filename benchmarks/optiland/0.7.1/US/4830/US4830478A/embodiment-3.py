"""Projection television lens, 100 mm F/1.1, embodiment 3. Optiland 0.7.1.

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
DISTANCE = 1497.729  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -5.0693e-07, -3.7053e-11, -8.4144e-15, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.8692e-09, -9.2103e-12, -5.1426e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -6.4958e-07, 3.5222e-09, -2.3509e-12, 8.5944e-16, 8.7872e-20, 2.9566e-23, 4.2391e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (128.81, 18.64, 1.491),  # 1
    (761.21, 18.51, None),
    (122.89, 11.14, 1.491),
    (4987.4, 10.48, None),
    (188.82, 5.21, 1.805),  # 5
    (75.89, 9.07, None),
    (86.19, 23.17, 1.62),
    (-93.34, 44.16, None),
    (-39.63, 3.49, 1.491),
    (INF, 9.82, None),  # 10
    (INF, 10.33, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-3")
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
