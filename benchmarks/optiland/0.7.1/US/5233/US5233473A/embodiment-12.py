"""Rigid endoscope, objective and five relay lenses, field 110 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.039  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.075715, 1.1253e-07, 2.8302e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2322, 1.51633),  # 1
    (INF, 0.1548, None),
    (INF, 0.1548, 1.788),
    (0.7213, 0.2322, None),
    (INF, 1.6335, 1.788),  # 5
    (INF, 2.3604, 1.788),
    (-4.1084, 0.0774, None),
    (2.1253, 1.3699, 1.63854),
    (-1.3537, 0.5418, 1.84666),
    (-4.0287, 0.0774, None),  # 10
    (16.5772, 0.5418, 1.72825),
    (6.3663, 1.0758, 1.7725),
    (-5.2788, 3.0959, None),
    (12.6161, 18.5756, 1.62004),
    (INF, 1.308, None),  # 15
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (INF, 18.5756, 1.62004),
    (-8.804, 3.0959, None),  # 20
    (8.804, 18.5756, 1.62004),
    (INF, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),  # 25
    (INF, 18.5756, 1.62004),
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),
    (INF, 1.308, None),
    (11.9627, 2.0511, 1.6516),  # 30
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (INF, 18.5756, 1.62004),
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),  # 35
    (INF, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),
    (-6.0371, 2.1749, None),
    (INF, 18.5756, 1.62004),  # 40
    (-8.804, 3.0959, None),
    (8.804, 18.5756, 1.62004),
    (INF, 1.308, None),
    (11.9627, 2.0511, 1.6516),
    (-2.7027, 1.0449, 1.8061),  # 45
    (-6.0371, 2.1749, None),
    (INF, 16.7799, 1.62004),
    (INF, 1.6795, 1.51633),
    (-19.5299, 1.698314, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-12")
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


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
out["image_height"] = None  # this program cannot calculate it
out["distortion"] = None  # this program cannot calculate it
print(json.dumps(out))
