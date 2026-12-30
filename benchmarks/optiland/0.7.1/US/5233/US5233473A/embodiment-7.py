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
EPD = 0.044  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.023539, -4.1655e-09, 7.2219e-15),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2365, 1.51633),  # 1
    (INF, 0.1577, None),
    (INF, 0.1577, 1.788),
    (0.5781, 0.2365, None),
    (INF, 0.6587, 1.788),  # 5
    (INF, 3.2828, 1.788),
    (-1.7834, 0.0788, None),
    (3.8305, 1.3953, 1.63854),
    (-1.3401, 0.5518, 1.84666),
    (-2.3263, 0.0202, None),  # 10
    (-3.4179, 0.5518, 1.72825),
    (4.7448, 1.0957, 1.7725),
    (18.8989, 3.1532, None),
    (15.2419, 18.919, 1.62004),
    (INF, 1.3322, None),  # 15
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (INF, 18.919, 1.62004),
    (-8.9668, 3.1532, None),  # 20
    (8.9668, 18.919, 1.62004),
    (INF, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),  # 25
    (INF, 18.919, 1.62004),
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),
    (INF, 1.3322, None),
    (12.1839, 2.089, 1.6516),  # 30
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (INF, 18.919, 1.62004),
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),  # 35
    (INF, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),
    (-6.1487, 2.2151, None),
    (INF, 18.919, 1.62004),  # 40
    (-8.9668, 3.1532, None),
    (8.9668, 18.919, 1.62004),
    (INF, 1.3322, None),
    (12.1839, 2.089, 1.6516),
    (-2.7527, 1.0642, 1.8061),  # 45
    (-6.1487, 2.2151, None),
    (INF, 17.0902, 1.62004),
    (INF, 1.7106, 1.51633),
    (-19.891, 1.736627, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-7")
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
