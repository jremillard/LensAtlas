"""Projection lens for a television tube, 135 mm, F/1.09. Optiland 0.7.1.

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
DISTANCE = 2077.7  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.3735, 1.17e-07, -2.291e-11, 8.188e-15, -8.926e-19),
    3: (-0.01, -7.413e-08, 3.211e-12, -3.803e-16, -7.314e-20),
    4: (-1.0539, 1.422e-07, 1.141e-12, -1.251e-16, -1.817e-21),
    5: (-1.0312, -1.517e-06, 8.428e-10, -3.809e-13, 5.421e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 7.0, 1.491),  # 1
    (-512.41, 114.03, None),
    (96.92, 42.0, 1.491),
    (-161.68, 89.43, None),
    (-63.84, 3.0, 1.491),  # 5
    (INF, 0.1, None),
    (INF, 12.5, 1.491),
    (INF, 5.5, None),  # 8
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4300817A/table-2")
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
