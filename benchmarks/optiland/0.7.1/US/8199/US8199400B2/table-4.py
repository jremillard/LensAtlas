"""Immersion lithography system with 2 mirrors in line, 4:1, NA 1.2, second example. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.193  # um
STOP = 23
EPD = 1.0  # no value depends on it
DISTANCE = 35.793949  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    11: (-0.536388, 0.0, 1.4e-13, -1.27e-17, 1.6e-21, -8.54e-26, 2.08e-30),
    12: (-0.289717, 0.0, 1.67e-15, 7.77e-21, 1.74e-23, -1.14e-27, 3.15e-32),
    20: (0.0, 1.38e-07, 1.67e-12, -1.05e-16, 6.8e-21, -2.06e-24, 1.25e-28),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (120.118526, 42.934369, 1.5607857),  # 1
    (412.405523, 126.645729, None),
    (633.242338, 22.659816, 1.5607857),
    (-210.086581, 46.042292, None),
    (130.137899, 30.712802, 1.5607857),  # 5
    (-522.603119, 34.752273, None),
    (-1187.517919, 12.0, 1.5607857),
    (114.106019, 28.350504, None),
    (222.108344, 30.902208, 1.5607857),
    (-299.15163, 256.466683, None),  # 10
    (-150.205889, -216.466684, "mirror"),
    (198.80711, 372.659505, "mirror"),
    (281.738211, 19.28133, 1.5607857),
    (125.854932, 30.787413, None),
    (774.983336, 12.0, 1.5607857),  # 15
    (190.931672, 31.687547, None),
    (-741.767142, 42.517621, 1.5607857),
    (-141.29554, 16.921402, None),
    (161.709504, 50.734927, 1.5607857),
    (256.329089, 15.962417, None),  # 20
    (231.628153, 52.349429, 1.5607857),
    (-355.162157, 24.394096, None),
    (INF, 0.0, None),
    (298.995001, 34.357885, 1.5607857),
    (-413.984465, 1.0, None),  # 25
    (175.550604, 30.458976, 1.5607857),
    (577.927994, 1.0, None),
    (62.317914, 30.663962, 1.5607857),
    (131.702852, 0.1, None),
    (50.0, 29.329548, 1.5607857),  # 30
    (INF, 3.0, 1.43667693),  # 31
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US8199400B2/table-4")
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
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
