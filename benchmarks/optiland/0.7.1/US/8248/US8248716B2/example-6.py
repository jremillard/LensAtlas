"""Camera lens, 11 elements, 12.284 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.6  # no value depends on it

POSITIONS = {  # object distance, d20, d22
    1: (INF, 3.48469, 15.406524),
    2: (139.09, 1.52603, 17.365124),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 0.00015994, -1.1162e-06, 5.9731e-09, -4.8178e-12, 0.0),
    4: (0.0, 0.00013056, -6.6759e-07, -3.3742e-09, 6.3499e-11, 0.0),
    19: (0.0, -4.3195e-05, 6.1923e-07, 2.9149e-08, -3.7518e-10, 0.0),
    20: (0.0, 8.1887e-05, 7.9579e-07, 3.024e-08, -3.0483e-10, 4.3914e-13),
    21: (0.0, -0.00011919, 7.1991e-07, 1.1393e-09, -3.0161e-11, 0.0),
    22: (0.0, -0.00014658, 6.8761e-07, 4.7438e-09, -3.9115e-11, 0.0),
}  # fmt: skip


def rows(d20, d22):
    """Surfaces 1 to 22: radius, thickness, index."""
    return [
        (23.888, 1.3, 1.804),  # 1
        (13.3, 2.701, None),
        (30.475, 1.3, 1.497),
        (13.514, 3.4, None),
        (26.549, 3.172, 1.84666),  # 5
        (-290.74, 0.645, None),
        (-54.653, 1.2, 1.48749),
        (12.835, 3.088, None),
        (318.454, 1.5, 1.84666),
        (37.885, 0.1, None),  # 10
        (12.537, 4.305, 1.83481),
        (-23.549, 1.2, 1.84666),
        (-73.992, 4.623, None),
        (INF, 2.481, None),
        (-7.009, 0.7, 1.84666),  # 15
        (-22.317, 0.1, None),
        (46.601, 4.766, 1.741),
        (-12.635, 0.1, None),
        (-15.255, 2.7, 1.80139),
        (-11.663, d20, None),  # 20
        (26.342, 2.634, 1.58913),
        (85.0, d22, None),  # 22
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8248716B2/example-6")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
print(json.dumps(out))
