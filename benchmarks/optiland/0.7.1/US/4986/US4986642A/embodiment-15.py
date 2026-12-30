"""Endoscope objective, 16 elements, 1 mm, f/4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 16
EPD = 0.05  # no value depends on it

ASPHERES = {  # surface: K, A2, A4, A6
    1: (0.0, 0.04734, 0.0028486, 1.383e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.5151, 1.8061),  # 1
    (1.548, 1.0947, None),
    (-32.0618, 0.2382, 1.883),
    (1.9176, 0.4829, None),
    (-40.3883, 0.5473, 1.72),  # 5
    (-3.8023, 0.264, None),
    (-8.3419, 0.322, 1.883),
    (3.2531, 0.9723, 1.64769),
    (-2.7882, 0.4572, None),
    (-11.0959, 0.5023, 1.883),  # 10
    (1.6864, 0.7727, 1.61293),
    (-3.6716, 0.1159, None),
    (-29.0264, 0.8564, 1.51742),
    (-1.226, 0.3091, 1.883),
    (-1.6085, 0.2576, None),  # 15
    (INF, 0.3735, None),
    (-1.6954, 0.2704, 1.7725),
    (1.4205, 0.9659, 1.6727),
    (-9.1777, 0.5924, None),
    (-4.3535, 0.9015, 1.56384),  # 20
    (-2.0509, 0.1288, None),
    (INF, 0.322, 1.51633),
    (INF, 0.7727, None),
    (9.8802, 0.9015, 1.53256),
    (-2.3117, 0.322, 1.84666),  # 25
    (-3.8751, 0.0644, None),
    (4.5422, 1.0174, 1.72916),
    (-4.5422, 0.322, 1.72825),
    (3.1314, 0.953, None),
    (INF, 1.6549, 1.54869),  # 30
    (INF, 0.9659, 1.51633),
    (INF, 4.9697, 1.695),
    (INF, 0.0013, None),
    (INF, 0.6967, 1.695),
    (INF, 0.001, None),  # 35
    (INF, 0.322, 1.51633),
    (INF, -0.2161932, None),  # 37
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4986642A/embodiment-15")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^2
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
