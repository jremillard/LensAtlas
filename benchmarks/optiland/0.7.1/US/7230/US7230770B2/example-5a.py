"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 8
EPD = 0.57  # no value depends on it
DISTANCE = 1030.09  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.744, -6.487848e-06, 5.692129e-09, -9.02904e-13, -2.78973e-15, 1.96219e-18, -4.460521e-22),
    2: (-0.8809, -4.916666e-06, -1.933047e-09, 1.627059e-11, 6.612435e-15, -4.638377e-17, 2.784981e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (57.4987, 5.0, 1.491738),  # 1
    (21.2987, 31.9683, None),
    (-115.7431, 2.4, 1.602999),
    (26.9381, 35.74898, None),
    (62.8213, 6.0, 1.72047),  # 5
    (-160.5358, 22.0, None),
    (INF, 17.28601, None),
    (INF, 1.79865, None),
    (INF, 10.0, None),
    (-118.9178, 7.0, 1.496998),  # 10
    (-19.5721, 1.4, 1.834803),
    (-53.8513, 10.16336, None),
    (197.4438, 6.08204, 1.496998),
    (-45.2466, 0.3, None),
    (206.2564, 1.8, 1.7725),  # 15
    (36.4127, 8.03756, 1.496998),
    (-76.5915, 0.3, None),
    (42.4284, 5.8, 1.496998),
    (-349.1355, 3.0, None),
    (INF, 27.0, 1.516328),  # 20
    (INF, 4.24, 1.92286),
    (INF, 20.0, 1.84666),
    (INF, 0.25, 1.541),
    (INF, 0.1, None),
    (INF, 0.5, 1.835),  # 25
    (INF, 0.44, 1.58547),
    (INF, 2.0, None),
    (INF, 1.1, 1.516328),
    (INF, 0.00328, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-5a")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["image"] = focus(lens)
out["magnification"] = magnification(lens)
print(json.dumps(out))
