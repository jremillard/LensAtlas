"""Wide-angle lens, 12 elements, 18.5 mm, f/3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.86  # no value depends on it

POSITIONS = {  # object distance, d9, d14
    1: (INF, 8.969, 2.39),
    2: (157.81, 9.83, 1.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-1.0, 1.075e-05, -1.138e-07, -5.587e-10, -2.823e-12),
    21: (0.0, 3.891e-05, 2.605e-07, 2.317e-10, 0.0),
}  # fmt: skip


def rows(d9, d14):
    """Surfaces 1 to 21: radius, thickness, index."""
    return [
        (29.578, 1.3, 1.7725),  # 1
        (13.764, 4.892, None),
        (25.291, 1.2, 1.804),
        (14.414, 0.2, 1.527),
        (11.542, 3.867, None),  # 5
        (27.533, 3.289, 1.65632),
        (-669.297, 0.2, None),
        (69.825, 1.3, 1.72916),
        (15.016, d9, None),
        (27.328, 7.0, 1.62004),  # 10
        (-28.446, 1.5, 1.804),
        (205.397, 0.2, None),
        (23.242, 5.0, 1.51742),
        (-33.121, d14, None),
        (40.798, 4.865, 1.48749),  # 15
        (-16.31, 1.4, 1.84666),
        (-41.713, 2.906, None),
        (-408.606, 1.949, 1.834),
        (22.117, 0.484, None),
        (34.073, 2.595, 1.58636),  # 20
        (-27.465, 36.401666, None),  # 21
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US6687061B2/embodiment-4")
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_2"] = magnification(lens)
print(json.dumps(out))
