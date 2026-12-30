"""Projection lens for flat display panels, wide angle. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 9
EPD = 0.34  # no value depends on it
DISTANCE = 598.901  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0, 1.473936e-06, 1.384807e-09, 7.998037e-13, -2.162996e-16, -2.297162e-19, 4.067107e-22),
    2: (-1.0, 1.577617e-06, 2.081115e-09, 1.79232e-13, 1.283889e-14, 1.843717e-17, -4.317552e-20),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (64.9391, 5.0, 1.491738),  # 1
    (22.8728, 26.17379, None),
    (30382.74, 2.5, 1.833995),
    (16.7146, 29.75796, None),
    (INF, 25.0, None),  # 5
    (40.435, 3.5, 1.84666),
    (-2552.324, 1.0, None),
    (INF, 1.86601, None),
    (INF, 11.86539, None),
    (INF, 5.2, None),  # 10
    (263.2549, 5.0, 1.48749),
    (-18.7263, 1.2, 1.833995),
    (42.7349, 0.7, None),
    (28.576, 6.5, 1.496998),
    (-36.7839, 0.2, None),  # 15
    (55.3202, 1.2, 1.833995),
    (16.7641, 8.9, 1.496998),
    (-81.5454, 0.2, None),
    (24.7515, 7.0, 1.496998),
    (-106.6722, 6.0, None),  # 20
    (INF, 23.0, 1.5168),
    (INF, 5.5, None),
    (INF, 3.0, 1.5094),
    (INF, 0.48246, None),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US7230770B2/example-6b")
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
