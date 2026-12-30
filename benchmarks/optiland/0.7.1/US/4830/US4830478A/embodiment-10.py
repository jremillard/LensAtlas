"""Projection television lens, 100 mm F/1.05, embodiment 10. Optiland 0.7.1.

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
DISTANCE = 1512.109  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.1405e-07, 1.21e-10, -1.0955e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 6.0573e-07, 1.3943e-10, -8.7685e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 5.5773e-07, 3.1334e-09, -2.6303e-12, 8.1319e-16, 8.9559e-20, 3.0685e-23, 4.4281e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.26, 14.82, 1.491),  # 1
    (149.49, 15.08, None),
    (112.53, 10.99, 1.62),
    (-753.53, 10.58, None),
    (1120.71, 3.43, 1.673),  # 5
    (63.99, 11.82, None),
    (83.05, 21.77, 1.62),
    (-96.77, 48.6, None),
    (-40.44, 3.43, 1.491),
    (INF, 5.47, None),  # 10
    (INF, 10.3, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-10")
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
