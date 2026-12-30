"""Wide-angle projection lens with a Fresnel lens, 12 and 15 times. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 7  # not given in the patent
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d6, d15, d19
    1: (10.7921, 0.207, 1.8359, 0.006029929),
    2: (13.6976, 0.2239, 1.8171, 0.005812849),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.2402, -0.1125, 0.05244, -0.008243),
    2: (0.0, 0.2956, 0.005078, 0.01067, 0.1088),
    5: (0.0, -0.04879, -0.07411, -0.01287, 0.0848),
    6: (0.0, -0.1178, -0.09447, -0.1152, -0.00621),
    8: (0.0, -0.1665, -0.05786, -0.1031, -0.07671),
    9: (0.0, 0.1515, 0.1975, -0.03521, -0.05718),
    17: (-7.9807, -0.03372, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 19: radius, thickness, index."""
    return [
        (2.103, 0.1952, 1.4902),  # 1
        (0.8768, 0.5236, None),
        (1.3702, 0.1115, 1.6669),
        (0.7297, 0.7738, None),
        (6.5647, 0.1766, 1.5836),  # 5
        (-2.3802, d6, None),
        (INF, 0.5931, None),
        (-1.5977, 0.0809, 1.491),
        (-1.4856, 0.0038, None),
        (-66.9223, 0.3625, 1.6236),  # 10
        (-1.0789, 0.0037, None),
        (-2.4235, 0.0929, 1.8467),
        (3.092, 0.0037, None),
        (2.9613, 0.4333, 1.6284),
        (-1.5784, d15, None),  # 15
        (INF, 0.0372, 1.4902),
        (-2.0425, 0.1859, None),
        (INF, 0.0558, 1.5163),
        (INF, d19, None),  # 19
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US5946144A/example-4")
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


def magnification(lens):
    return value(lens.paraxial.magnification())


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["m_1"] = magnification(lens)
out["fg1"] = focal_length(build(table[0:6], first=1))
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
