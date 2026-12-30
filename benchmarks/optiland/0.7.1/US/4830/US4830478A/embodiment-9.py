"""Projection television lens, 100 mm F/1.05, embodiment 9. Optiland 0.7.1.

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
DISTANCE = 1513.968  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.0, -1.1002e-07, 1.1505e-10, -1.0133e-13, 0.0, 0.0, 0.0, 0.0),
    2: (0.0, 5.8585e-07, 1.3774e-10, -8.0329e-14, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 4.871e-07, 3.0672e-09, -2.5403e-12, 7.8804e-16, 8.6092e-20, 2.9169e-23, 4.1738e-27),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (77.36, 14.87, 1.491),  # 1
    (155.39, 14.84, None),
    (111.03, 11.03, 1.62),
    (-1133.31, 10.65, None),
    (751.65, 3.45, 1.683),  # 5
    (63.75, 11.78, None),
    (82.62, 21.73, 1.62),
    (-97.05, 48.91, None),
    (-40.39, 3.45, 1.491),
    (INF, 5.34, None),  # 10
    (INF, 10.34, 1.536),
    (INF, 0.0, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4830478A/embodiment-9")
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
