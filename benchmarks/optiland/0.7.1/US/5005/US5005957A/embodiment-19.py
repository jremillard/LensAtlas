"""Rigid endoscope: objective and relay lenses, 19 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7
EPD = 0.048  # no value depends on it

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 0.22613, -0.16693),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.0885, 1.769),  # 1
    (INF, 0.059, None),
    (4.8865, 0.3835, 1.78472),
    (INF, 0.118, 1.58144),
    (0.354, 0.236, None),  # 5
    (INF, 0.7563, 1.8061),
    (INF, 2.0048, 1.8061),
    (-1.2746, 0.0885, None),
    (2.446, 0.885, 1.60311),
    (-0.931, 0.295, 1.84666),  # 10
    (-4.0838, 0.8348, None),
    (-0.8024, 0.295, 1.58144),
    (INF, 0.6785, 1.60311),
    (-1.1749, 2.0649, None),
    (5.5838, 12.8909, 1.62004),  # 15
    (INF, 0.7611, None),
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),
    (-7.4569, 0.531, None),
    (INF, 12.8909, 1.62004),  # 20
    (-5.5838, 2.3599, None),
    (5.5838, 12.8909, 1.62004),
    (INF, 0.7611, None),
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),  # 25
    (-7.4569, 0.531, None),
    (INF, 12.8909, 1.62004),
    (-5.5838, 2.3599, None),
    (5.5838, 12.8909, 1.62004),
    (INF, 0.7611, None),  # 30
    (4.1673, 0.295, 1.8061),
    (1.9038, 0.885, 1.6516),
    (-7.4569, 0.531, None),
    (INF, 12.8909, 1.62004),
    (-4.1673, 1.03232, None),  # 35
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5005957A/embodiment-19")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
out["f_objective"] = focal_length(build(ROWS[0:14], first=1))
print(json.dumps(out))
