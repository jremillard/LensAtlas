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
    10: (0.0, 0.028058, -4.1412e-07, -2.3294e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.226, 1.51633),  # 1
    (INF, 0.1507, None),
    (INF, 0.1507, 1.788),
    (0.4115, 0.226, None),
    (INF, 0.3574, 1.788),  # 5
    (INF, 3.4091, 1.788),
    (-2.0163, 0.0753, None),
    (5.0184, 1.3334, 1.63854),
    (-1.8171, 0.5273, 1.84666),
    (-2.2332, 0.4631, None),  # 10
    (-6.0563, 0.5273, 1.72825),
    (1.0686, 1.0471, 1.7725),
    (3.6977, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (INF, 1.2731, None),  # 15
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (INF, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),  # 20
    (8.5689, 18.0794, 1.62004),
    (INF, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),  # 25
    (INF, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (INF, 1.2731, None),
    (11.6431, 1.9963, 1.6516),  # 30
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (INF, 18.0794, 1.62004),
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),  # 35
    (INF, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),
    (-5.8758, 2.1168, None),
    (INF, 18.0794, 1.62004),  # 40
    (-8.5689, 3.0132, None),
    (8.5689, 18.0794, 1.62004),
    (INF, 1.2731, None),
    (11.6431, 1.9963, 1.6516),
    (-2.6305, 1.017, 1.8061),  # 45
    (-5.8758, 2.1168, None),
    (INF, 16.3317, 1.62004),
    (INF, 1.6346, 1.51633),
    (-19.0082, 1.593451, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-4")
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
