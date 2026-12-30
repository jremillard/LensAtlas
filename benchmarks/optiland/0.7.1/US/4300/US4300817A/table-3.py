"""Projection lens for a television tube, 135 mm, F/1.2. Optiland 0.7.1.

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
DISTANCE = 2171.1  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.01, 1.667e-07, -3.704e-11, 1.238e-14, -1.362e-18),
    4: (-1.0, 1.425e-07, 4.427e-12, -9.792e-16, 6.111e-20),
    5: (-0.01, 2.362e-08, -6.453e-11, -2.695e-14, 1.78e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.491),  # 1
    (-380.24, 101.52, None),
    (106.37, 36.0, 1.491),
    (-154.53, 91.66, None),
    (-61.31, 4.0, 1.491),  # 5
    (INF, 1.0, None),
    (INF, 8.0, 1.491),
    (INF, 5.5, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4300817A/table-3")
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
