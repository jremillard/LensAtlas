"""Wide-angle projection lens with a long back distance, 41.21 mm, F/2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 8
EPD = 1.0  # no value depends on it
DISTANCE = 820.8337  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 4.8361e-08, 6.287e-10, -2.7386e-13, 5.031e-17, 7.3191e-23, -9.1572e-26),
    13: (0.0, 3.1608e-06, -1.8013e-09, 7.1687e-12, -1.0824e-14, 7.7148e-18, -2.1739e-21),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (93.1619, 7.0, 1.49354),  # 1
    (46.6574, 24.3937, None),
    (158.9949, 6.0, 1.64128),
    (53.0765, 78.0459, None),
    (-155.905, 2.2182, 1.8393),  # 5
    (22.2678, 12.0, 1.81264),
    (-219.54, 17.12, None),
    (INF, 6.745, None),
    (-260.1993, 11.0, 1.51872),
    (-33.9132, 2.6619, 1.81264),  # 10
    (372.8117, 0.2, None),
    (110.0612, 12.0, 1.49354),
    (-89.6261, 2.8, None),
    (-80.3868, 10.0, 1.51872),
    (-52.1945, 0.0, None),  # 15
    (-257.6454, 17.0, 1.51872),
    (-50.7737, 170.0131, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5218480A/table-8")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
print(json.dumps(out))
