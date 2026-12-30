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
EPD = 0.038  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -0.013138, -1.7962e-08, -2.447e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.2265, 1.51633),  # 1
    (INF, 0.151, None),
    (INF, 0.151, 1.788),
    (0.3665, 0.2265, None),
    (INF, 0.2085, 1.788),  # 5
    (INF, 3.5657, 1.788),
    (-1.7664, 0.0755, None),
    (3.1657, 1.3361, 1.63854),
    (-1.2832, 0.5284, 1.84666),
    (-2.2217, 0.4437, None),  # 10
    (-1.6415, 0.5284, 1.72825),
    (5.6173, 1.0492, 1.7725),
    (-23.3361, 3.0194, None),
    (16.3164, 18.1161, 1.62004),
    (INF, 1.2757, None),  # 15
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (INF, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),  # 20
    (8.5863, 18.1161, 1.62004),
    (INF, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),  # 25
    (INF, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),
    (INF, 1.2757, None),
    (11.6668, 2.0003, 1.6516),  # 30
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (INF, 18.1161, 1.62004),
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),  # 35
    (INF, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),
    (-5.8877, 2.1211, None),
    (INF, 18.1161, 1.62004),  # 40
    (-8.5863, 3.0194, None),
    (8.5863, 18.1161, 1.62004),
    (INF, 1.2757, None),
    (11.6668, 2.0003, 1.6516),
    (-2.6359, 1.019, 1.8061),  # 45
    (-5.8877, 2.1211, None),
    (INF, 16.3649, 1.62004),
    (INF, 1.638, 1.51633),
    (-19.0469, 1.681713, None),  # 49
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5233473A/embodiment-8")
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
