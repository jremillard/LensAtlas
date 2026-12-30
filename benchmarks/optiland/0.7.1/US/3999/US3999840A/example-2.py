"""Camera lens, 13 elements, 14.3 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 14
EPD = 0.71  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 2.5263e-06, -7.4595e-10, 2.6068e-13, -1.5147e-17),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (141.395, 5.0, 1.60311),  # 1
    (31.477, 22.77, None),
    (61.359, 6.0, 1.72151),
    (936.733, 2.5, 1.7725),
    (27.667, 8.466, None),  # 5
    (80.973, 5.0, 1.80518),
    (-88.739, 5.958, 1.64328),
    (INF, 1.5, None),
    (INF, 1.8, 1.51633),
    (INF, 0.5, None),  # 10
    (20.662, 1.0, 1.7725),
    (9.627, 3.0, None),
    (16.95, 13.432, 1.48749),
    (-14.296, 3.0, None),
    (-28.095, 2.87, 1.62041),  # 15
    (21.179, 2.5, 1.72151),
    (89.099, 1.0, None),
    (-36.119, 1.0, 1.84666),
    (28.905, 7.0, 1.48749),
    (-16.098, 0.1, None),  # 20
    (66.585, 5.8, 1.7725),
    (-41.712, 36.5, None),  # 22
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US3999840A/example-2")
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
out["bf"] = focus(lens)
print(json.dumps(out))
