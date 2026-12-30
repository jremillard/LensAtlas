"""Rigid endoscope, objective and five relay lenses, field 100 degrees. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 0.041  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, 0.06865, 2.2166e-07, 4.9055e-13),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2208, 1.51633),  # 1
    (INF, 0.1472, None),
    (INF, 0.1472, 1.788),
    (0.4823, 0.2208, None),
    (INF, 0.8254, 1.788),  # 5
    (INF, 2.9722, 1.788),
    (-2.0219, 0.0736, None),
    (4.7913, 1.3027, 1.63854),
    (-1.2872, 0.5152, 1.84666),
    (-2.338, 0.5648, None),  # 10
    (-4.9163, 0.5152, 1.72825),
    (2.5517, 1.023, 1.7725),
    (-14.3095, 2.9439, None),
    (5.3249, 17.6634, 1.62004),
    (INF, 1.2438, None),  # 15
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (INF, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),  # 20
    (8.3717, 17.6634, 1.62004),
    (INF, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),  # 25
    (INF, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),
    (INF, 1.2438, None),
    (11.3752, 1.9503, 1.6516),  # 30
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (INF, 17.6634, 1.62004),
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),  # 35
    (INF, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),
    (-5.7406, 2.0681, None),
    (INF, 17.6634, 1.62004),  # 40
    (-8.3717, 2.9439, None),
    (8.3717, 17.6634, 1.62004),
    (INF, 1.2438, None),
    (11.3752, 1.9503, 1.6516),
    (-2.57, 0.9936, 1.8061),  # 45
    (-5.7406, 2.0681, None),
    (INF, 15.9559, 1.62004),
    (INF, 1.5971, 1.51633),
    (-18.5709, 1.435282, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-11")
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
