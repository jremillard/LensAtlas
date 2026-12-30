"""Lithography lens for 248 nm, NA 0.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.2484  # um
STOP = 31  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 110.356  # of the object

ROWS = [  # radius, thickness, index
    (-597.3748, 25.242, 1.5084),  # 1
    (-200.9166, 0.911, None),
    (196.2951, 67.818, 1.5084),
    (-409.7939, 0.844, None),
    (529.6446, 6.007, 1.5084),  # 5
    (181.3119, 14.179, None),
    (-356.9113, 6.776, 1.5084),
    (259.7156, 29.718, None),
    (-1951.4288, 11.249, 1.5084),
    (224.0588, 33.845, None),  # 10
    (-80.3909, 11.233, 1.5084),
    (559.5923, 8.464, None),
    (7435.86, 38.209, 1.5084),
    (-154.1071, 0.867, None),
    (578.7376, 41.988, 1.5084),  # 15
    (-221.7634, 0.86, None),
    (520.2543, 27.091, 1.5084),
    (-580.881, 0.86, None),
    (434.8497, 21.591, 1.5084),
    (-1469.6787, 0.86, None),  # 20
    (203.8777, 23.215, 1.5084),
    (822.6243, 71.754, None),
    (-778.1701, 8.174, 1.5084),
    (100.2296, 24.584, None),
    (-182.288, 10.755, 1.5084),  # 25
    (332.2997, 53.448, None),
    (-72.2384, 11.056, 1.5084),
    (2288.1473, 11.5, None),
    (-297.2735, 22.609, 1.5084),
    (-139.2217, 1.289, None),  # 30
    (-5373.4418, 36.531, 1.5084),
    (-145.1851, 0.86, None),
    (638.7734, 54.278, 1.5084),
    (-341.527, 0.86, None),
    (247.9732, 26.877, 1.5084),  # 35
    (1983.1986, 0.86, None),
    (160.137, 28.237, 1.5084),
    (339.1395, 0.862, None),
    (106.1048, 70.038, 1.5084),
    (73.3426, 54.566, None),  # 40
    (44.7083, 16.217, 1.5084),
    (95.4941, 12.459, None),  # 42
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US5805344A/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
