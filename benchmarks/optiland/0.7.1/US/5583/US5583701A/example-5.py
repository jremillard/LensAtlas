"""Zoom lens, 16 elements, 35.8 to 67.801 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d16, d23, d29, d33
    1: (0.95, 4.133, 10.486, 8.08, 0.7, 45.069283),
    2: (9.287, 4.399, 5.089, 4.035, 15.993, 45.068974),
    3: (16.954, 3.557, 1.05, 1.199, 27.591, 45.067364),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -1.8233e-06, 3.6133e-09, -2.6224e-11, 5.9354e-14),
    24: (0.0, -2.9609e-06, 2.7835e-09, -9.82e-13, 4.2203e-15),
}  # fmt: skip


def rows(d6, d12, d16, d23, d29, d33):
    """Surfaces 1 to 33: radius, thickness, index."""
    return [
        (425.1976, 2.0, 1.80518),  # 1
        (128.8064, 0.5, None),
        (144.4125, 6.75, 1.497),
        (-142.2381, 0.15, None),
        (48.9791, 5.5, 1.617),  # 5
        (131.6653, d6, None),
        (57.288, 1.6, 1.8061),
        (21.3406, 4.6377, None),
        (-139.3862, 1.6, 1.66755),
        (40.7687, 0.1, None),  # 10
        (35.6379, 4.0, 1.84666),
        (683.3775, d12, None),
        (-30.8798, 1.4, 1.617),
        (265.6447, 0.1, None),
        (126.3759, 2.67, 1.84666),  # 15
        (1981.0403, d16, None),
        (INF, 1.1777, None),
        (83.8656, 4.2, 1.83481),
        (-105.9649, 0.15, None),
        (76.8254, 3.85, 1.83481),  # 20
        (-209.8216, 4.9586, None),
        (-40.472, 1.5, 1.68893),
        (425.63, d23, None),
        (372.7067, 4.36, 1.83481),
        (-47.1283, 0.1, None),  # 25
        (-48.2821, 2.67, 1.80518),
        (107.0013, 5.1205, None),
        (-244.7702, 5.36, 1.8044),
        (-40.9956, d29, None),
        (87.2427, 8.0, 1.603),  # 30
        (-51.144, 0.4464, None),
        (-46.3868, 1.75, 1.84666),
        (-88.2916, d33, None),  # 33
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5583701A/example-5")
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
